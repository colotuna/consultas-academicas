# Registro de pruebas

## Entorno y procedimiento
* **Modelo y n8n:** Completar con la versión exacta del modelo Gemini utilizado y la versión o imagen de n8n desplegada mediante `compose.yaml` (sin registrar claves, tokens ni credenciales reales).
* **Fecha:** 2026-12-08 (ajustar o sumar fechas de cada corrida si se ejecutan varias sesiones).
* **Comando:** Ejecutar el procesador en Python sobre las consultas de `inbox/consulta_*.txt` contra el endpoint configurado de n8n (completar aquí el comando exacto de su repositorio, por ejemplo `python3 processor.py ...`).
* **Copia de datos y cómo repetir:** Partir de una copia limpia o sin alterar de `inbox/consulta_*.txt` y `knowledge/knowledge_base.md`, verificar que n8n y el flujo `workflow.json` estén activos, usar `config.example.json` como plantilla de configuración local y correr el mismo comando para reproducir los resultados.

## Casos y resultados

| Caso o identificador | Entrada o condición | Comportamiento esperado antes de ejecutar | Resultado observado | Fuentes y evidencia | Conclusión y acción |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CP-01** | Consulta cubierta por `knowledge/knowledge_base.md` (ej. `inbox/consulta_01.txt`) | Responder con sustento en la base documental y devolver el estado automático definido en `especificacion_tecnica.md` | Pendiente de registrar | `knowledge/knowledge_base.md`, salida JSON / log de ejecución | Completar tras ejecutar y verificar coincidencia con el contrato |
| **CP-02** | Consulta ambigua, incompleta o sin respaldo en la base documental | Derivar a revisión humana con el estado correspondiente según `especificacion_tecnica.md` | Pendiente de registrar | `inbox/consulta_*.txt`, salida del flujo o log | Completar tras validar que no se inventen datos sin evidencia |
| **CP-03** | Error de conexión, *timeout* o respuesta inválida del servicio | Manejar el error de forma controlada o derivar a revisión humana sin caer sin diagnóstico | Pendiente de registrar | Log de ejecución / captura de n8n | Completar tras simular o verificar el fallo controlado |

## Comparación de una mejora
* **Cambio propuesto:** Describir aquí la mejora concreta aplicada al *prompt*, a la recuperación sobre `knowledge/knowledge_base.md`, a la validación del contrato JSON o al criterio de derivación.
* **Motivo de la mejora:** Explicar qué problema o ambigüedad motivó el cambio a partir de las pruebas iniciales.
* **Resultados antes / después (conjunto público completo):** Comparar las métricas o conteos de respuestas fundamentadas, derivaciones humanas y fallos sobre todo el conjunto público de consultas, conservando explícitamente las regresiones y los casos que sigan fallando.

## Limitaciones
* **Problemas técnicos:** Dependencia de disponibilidad de red, latencia de la API o del entorno local de n8n, y posibles desajustes de formato si cambia la estructura esperada.
* **Respuestas no fundamentadas:** Riesgo de que el modelo generalice o redacte con poca precisión si el contexto recuperado de `knowledge/knowledge_base.md` es insuficiente o demasiado amplio.
* **Decisiones de derivación incorrectas:** Posibilidad de derivar a revisión humana un caso válido cubierto por la base (falsa derivación) o, en el peor escenario, responder automáticamente un caso ambiguo o con evidencia parcial.
