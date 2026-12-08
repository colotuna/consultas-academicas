# Consultas Académicas — Asistente Automatizado con IA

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

