from http_client import call_n8n, WebhookError

WEBHOOK_URL = "http://localhost:5678/webhook/consultas"

payload = {"id": "prueba_001", "question": "¿Cómo puedo contactar al área administrativa?"}

try:
    respuesta = call_n8n(WEBHOOK_URL, payload)
    print(respuesta)
except WebhookError as exc:
    print(f"Fallo técnico: {exc}")