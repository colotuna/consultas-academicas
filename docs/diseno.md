# Diseño técnico — Sistema inteligente de gestión de consultas (Centro Horizonte)

## Propósito y alcance
Procesa consultas entrantes para **Centro Horizonte**, responde con evidencia de `knowledge/knowledge_base.md` mediante Gemini a través de n8n y Python, o deriva a revisión humana cuando falta respaldo documental.

## Flujo de una consulta
1. **Entrada:** Consulta desde `inbox/consulta_*.txt` o disparador del flujo.
2. **Transporte (`http_client.py`):** Envío mediante `call_n8n` hacia el endpoint configurado.
3. **Orquestación (`workflow.json`):** Recepción y coordinación del flujo en n8n.
4. **Procesamiento (`processor.py`):** Consulta de `knowledge/knowledge_base.md`, llamada a Gemini y evaluación de evidencia según `especificacion_tecnica.md`.
5. **Salida y derivación:** Entrega de respuesta automática o escalado a revisión humana.

## Decisiones y consideraciones
* Separación de responsabilidades entre `workflow.json` (flujo en n8n) y `processor.py` (lógica y validación en Python).
* Uso de `config.example.json` como referencia sin guardar claves ni credenciales en el repositorio.
