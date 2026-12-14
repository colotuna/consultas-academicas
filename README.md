# Consultas Académicas — Asistente Automatizado con IA

# Documentación de la solución del equipo

## Nombre del equipo e integrantes

* **Equipo:** [Grupo FIM]
* **Integrantes:**
  * Mathias Musto
  * Franco Brajús
  * Isabel Perazzo

Proyecto integrador desarrollado en el marco del curso **"Desarrollo de soluciones digitales con IA"** de **UTEC**.

El sistema automatiza la atención y respuesta a consultas frecuentes dirigidas a una institución educativa, integrando tres componentes principales:
- **Python:** Cliente encargado de enviar las consultas y procesar las respuestas.
- **n8n:** Orquestador visual del flujo de trabajo mediante webhooks.
- **Gemini Flash (Google):** Modelo de lenguaje encargado de generar respuestas precisas y contextualizadas.

![Asistente Automatizado con IA](Banner.jpg)

---

## Arquitectura del flujo

```text
[Usuario / Script Python] ──(POST Webhook)──▶ [n8n] ──▶ [API Gemini Flash]
                                                │
[Respuesta al usuario]   ◀──(JSON Response)─────┘
```
## Interpretación del flujo

1 # Entrada: El usuario realiza una consulta a través del script en Python.

2 # Orquestación: Python envía la petición vía POST al webhook configurado en n8n.

3 # Procesamiento IA: n8n consulta la API de Gemini Flash con el contexto institucional y devuelve la respuesta estructurada al cliente.

---

## Qué construimos y cómo recorre el sistema una consulta

Construimos un prototipo para gestionar y responder consultas de **Centro Horizonte** combinando **n8n**, un procesador en **Python** (`processor.py`) y la **API de Gemini**.

Recorrido de una consulta:
1. **Ingreso:** Llega una consulta, python la filtra y en caso de ser válida dispara el flujo en **n8n**. 
2. **Validación y envío:** n8n prepara los datos y los envía al procesador en Python.
3. **Procesamiento con IA:** `processor.py` normaliza el texto, arma el prompt y consulta a la API de Gemini para clasificar o redactar una respuesta.
4. **Respuesta y registro:** n8n recibe el resultado, registra el evento y envía la salida correspondiente.

---

## Instalación, importación y ejecución desde una copia limpia

Consulta primero la [Guía común de instalación](docs/instalacion.md) para requisitos base y credenciales generales.

### 1. Clonar y preparar entorno
```bash
git clone [https://github.com/colotuna/consultas-academicas.git](https://github.com/colotuna/consultas-academicas.git)
cd consultas-academicas
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env

---

## Enlaces de documentación

* [`../docs/diseno.md`](../docs/diseno.md)
* [`../docs/bitacora.md`](../docs/bitacora.md)
* [`../docs/pruebas.md`](../docs/pruebas.md)

