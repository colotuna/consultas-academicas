"""Procesador de consultas del Centro Horizonte.

Lee las consultas de inbox/*.txt, las envía al webhook de n8n, valida la
respuesta contra el contrato de especificacion_tecnica.md y conserva los
resultados en un diccionario JSON indexado por identificador.

Uso:
    python processor.py                    # usa config.json o config.example.json
    python processor.py --config otra.json
    python processor.py --attempts 2 --pause 1

Códigos de salida:
    0  todas las consultas quedaron en resolved o needs_review
    1  alguna consulta quedó en error (se reintentará en la próxima ejecución)
    2  fallo de configuración o estado corrupto (no se sobrescribe nada)
"""

import argparse
import json
import os
import sys
import time
from pathlib import Path

from http_client import WebhookError, call_n8n

CATEGORIES = {
    "institucion", "cursos", "inscripciones", "horarios",
    "calendario", "certificaciones", "fuera_de_alcance",
}
SOURCES = {"institucion", "cursos", "inscripciones", "calendario", "certificaciones"}
STATUSES = {"resolved", "needs_review"}
FINAL_STATUSES = {"resolved", "needs_review"}  # no se vuelven a enviar
RESPONSE_KEYS = {"id", "category", "status", "answer", "reason", "sources"}

DEFAULT_ATTEMPTS = 3          # intentos por consulta en una misma ejecución
DEFAULT_PAUSE = 5             # segundos base entre reintentos (crece con cada intento)
MIN_LETTERS = 3               # letras mínimas para considerar que hay texto interpretable


class ConfigError(Exception):
    """Configuración ausente o inválida."""


class StateError(Exception):
    """El archivo de estado existe pero no se puede interpretar."""


# --------------------------------------------------------------------------
# Configuración
# --------------------------------------------------------------------------
def load_config(path: str | None) -> dict:
    candidates = [Path(path)] if path else [Path("config.json"), Path("config.example.json")]
    for candidate in candidates:
        if candidate.is_file():
            try:
                config = json.loads(candidate.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                raise ConfigError(f"No se pudo leer {candidate}: {exc}") from exc
            missing = {"webhook_url", "inbox_dir", "state_file"} - set(config)
            if missing:
                raise ConfigError(f"Faltan claves en {candidate}: {sorted(missing)}")
            return config
    raise ConfigError("No se encontró config.json ni config.example.json")


# --------------------------------------------------------------------------
# Lectura de consultas
# --------------------------------------------------------------------------
def list_queries(inbox_dir: Path) -> list[Path]:
    if not inbox_dir.is_dir():
        raise ConfigError(f"La carpeta de consultas no existe: {inbox_dir}")
    return sorted(inbox_dir.glob("*.txt"))


def query_id(path: Path) -> str:
    return path.stem  # consulta_001.txt -> consulta_001


def read_question(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()


# --------------------------------------------------------------------------
# Persistencia
# --------------------------------------------------------------------------
def load_state(state_file: Path) -> dict:
    """Devuelve el estado guardado. Si está corrupto, lanza StateError sin tocarlo."""
    if not state_file.exists():
        return {}
    try:
        state = json.loads(state_file.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise StateError(f"El archivo de estado {state_file} está corrupto: {exc}") from exc
    if not isinstance(state, dict) or not all(
        isinstance(k, str) and isinstance(v, dict) and v.get("status") for k, v in state.items()
    ):
        raise StateError(
            f"El archivo de estado {state_file} no tiene la estructura esperada "
            "(diccionario id -> objeto con 'status')."
        )
    return state


def save_state(state_file: Path, state: dict) -> None:
    """Escritura atómica: temporal + reemplazo, para no dejar un JSON a medias."""
    state_file.parent.mkdir(parents=True, exist_ok=True)
    tmp = state_file.with_suffix(state_file.suffix + ".tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, state_file)


# --------------------------------------------------------------------------
# Validación del contrato
# --------------------------------------------------------------------------
def validate_response(resp: dict, expected_id: str) -> str | None:
    """Devuelve None si la respuesta cumple el contrato, o el motivo del incumplimiento."""
    keys = set(resp)
    if keys != RESPONSE_KEYS:
        faltan, sobran = RESPONSE_KEYS - keys, keys - RESPONSE_KEYS
        return f"Propiedades incorrectas (faltan {sorted(faltan)}, sobran {sorted(sobran)})"
    if resp["id"] != expected_id:
        return f"id distinto del enviado: {resp['id']!r}"
    if resp["category"] not in CATEGORIES:
        return f"category inválida: {resp['category']!r}"
    if resp["status"] not in STATUSES:
        return f"status inválido: {resp['status']!r}"

    sources = resp["sources"]
    if not isinstance(sources, list) or not all(isinstance(s, str) for s in sources):
        return "sources debe ser una lista de cadenas"
    if len(set(sources)) != len(sources):
        return "sources contiene duplicados"
    invalid = [s for s in sources if s not in SOURCES]
    if invalid:
        return f"sources contiene fuentes no válidas: {invalid}"

    answer, reason = resp["answer"], resp["reason"]
    if resp["status"] == "resolved":
        if not isinstance(answer, str) or not answer.strip():
            return "resolved requiere answer no vacío"
        if reason is not None:
            return "resolved requiere reason null"
        if not sources:
            return "resolved requiere al menos una fuente"
    else:
        if answer is not None:
            return "needs_review requiere answer null"
        if not isinstance(reason, str) or not reason.strip():
            return "needs_review requiere reason no vacío"
    return None


# --------------------------------------------------------------------------
# Procesamiento de una consulta
# --------------------------------------------------------------------------
def local_rejection(question: str) -> str | None:
    """Prefiltro local: devuelve el motivo si la consulta no vale la pena enviarla al modelo.

    Descarta solo lo que no puede contener una pregunta: texto vacío o sin letras
    suficientes (solo símbolos, números, emojis o caracteres invisibles). No intenta
    detectar intentos de manipulación ni texto sin sentido con letras: eso lo decide el modelo.
    """
    if not question.strip():
        return "La consulta está vacía."
    letters = sum(1 for ch in question if ch.isalpha())
    if letters < MIN_LETTERS:
        return (
            f"La consulta no contiene texto interpretable (menos de {MIN_LETTERS} letras): "
            "solo símbolos, números o caracteres especiales."
        )
    return None


def local_entry(qid: str, rejection: str) -> dict:
    """Resultado derivado a revisión sin consultar al modelo. Cumple el contrato de seis propiedades."""
    return {
        "id": qid,
        "category": "fuera_de_alcance",
        "status": "needs_review",
        "answer": None,
        "reason": f"{rejection} Se derivó a revisión sin consultar al modelo (prefiltro local).",
        "sources": [],
        "origin": "prefiltro_local",  # campo extra solo del estado local, para distinguirlo del modelo
    }


def error_entry(qid: str, reason: str, attempts: int) -> dict:
    return {"id": qid, "status": "error", "reason": reason, "attempts": attempts}


def process_one(qid: str, question: str, url: str, attempts: int, pause: float) -> dict:
    """Envía la consulta con un máximo de `attempts` intentos. Nunca lanza por fallos técnicos."""
    last_reason = "sin intentos"
    for attempt in range(1, attempts + 1):
        try:
            resp = call_n8n(url, {"id": qid, "question": question})
        except WebhookError as exc:
            last_reason = f"Fallo del webhook: {exc}"
        else:
            problem = validate_response(resp, qid)
            if problem is None:
                return resp
            last_reason = f"Respuesta fuera de contrato: {problem}"

        print(f"    intento {attempt}/{attempts} falló: {last_reason}")
        if attempt < attempts:
            time.sleep(pause * attempt)  # espera creciente (útil ante límites de cuota)
    return error_entry(qid, last_reason, attempts)


# --------------------------------------------------------------------------
# Programa principal
# --------------------------------------------------------------------------
def run(config: dict, attempts: int, pause: float) -> int:
    inbox_dir = Path(config["inbox_dir"])
    state_file = Path(config["state_file"])
    url = config["webhook_url"]

    queries = list_queries(inbox_dir)
    state = load_state(state_file)  # si está corrupto, lanza StateError antes de procesar nada

    counts = {"resolved": 0, "needs_review": 0, "error": 0, "omitidas": 0, "prefiltradas": 0}
    print(f"{len(queries)} consultas en {inbox_dir}; {len(state)} con estado previo.")

    for path in queries:
        qid = query_id(path)
        previous = state.get(qid)
        if previous and previous["status"] in FINAL_STATUSES:
            counts["omitidas"] += 1
            print(f"- {qid}: omitida ({previous['status']})")
            continue

        print(f"- {qid}: procesando" + (" (reintento tras error)" if previous else ""))
        try:
            question = read_question(path)
        except (OSError, UnicodeDecodeError) as exc:
            result = error_entry(qid, f"No se pudo leer el archivo: {exc}", 0)
        else:
            rejection = local_rejection(question)
            if rejection:
                result = local_entry(qid, rejection)
                counts["prefiltradas"] += 1
            else:
                result = process_one(qid, question, url, attempts, pause)

        state[qid] = result
        save_state(state_file, state)  # se guarda tras cada consulta: una interrupción no pierde nada
        counts[result["status"]] += 1
        detail = result.get("category") if result["status"] != "error" else result["reason"]
        print(f"    -> {result['status']} ({detail})")

    print(
        "\nResumen: "
        f"{counts['resolved']} resolved, {counts['needs_review']} needs_review, "
        f"{counts['error']} error, {counts['omitidas']} omitidas. "
        f"{counts['prefiltradas']} derivadas por el prefiltro local (incluidas en needs_review, sin llamar a n8n)."
    )
    return 1 if counts["error"] else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Procesador de consultas del Centro Horizonte")
    parser.add_argument("--config", help="ruta de la configuración JSON")
    parser.add_argument("--attempts", type=int, default=DEFAULT_ATTEMPTS,
                        help=f"intentos por consulta (por defecto {DEFAULT_ATTEMPTS})")
    parser.add_argument("--pause", type=float, default=DEFAULT_PAUSE,
                        help=f"segundos base entre reintentos (por defecto {DEFAULT_PAUSE})")
    args = parser.parse_args()
    if args.attempts < 1:
        parser.error("--attempts debe ser al menos 1")

    try:
        return run(load_config(args.config), args.attempts, args.pause)
    except (ConfigError, StateError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
