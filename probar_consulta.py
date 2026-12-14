import sys
from pathlib import Path
from http_client import call_n8n, WebhookError

URL = "http://localhost:5678/webhook/consultas"  # Production URL

consulta_id = sys.argv[1]  # por ejemplo: consulta_009
texto = Path("inbox", f"{consulta_id}.txt").read_text(encoding="utf-8").strip()

try:
    r = call_n8n(URL, {"id": consulta_id, "question": texto})
    print(f"{r['id']} -> {r['status']} | categoría: {r['category']} | fuentes: {r['sources']}")
    print("answer:", r["answer"])
    print("reason:", r["reason"])
except WebhookError as exc:
    print(f"Fallo técnico: {exc}")