# Diseño de la solución

## Problema y alcance
El prototipo automatiza la gestión de consultas entrantes para una institución educativa, buscando responder con base en documentación de referencia mediante un modelo de lenguaje o derivar el caso a revisión humana cuando no existe respaldo suficiente, el contexto es ambiguo o se produce un error.

* **Alcance:** Procesa consultas individuales de entrada, coordina el transporte y la orquestación del flujo, evalúa la evidencia disponible y entrega una respuesta estructurada o una derivación a revisión humana según el contrato acordado.
* **Límites:** Es un prototipo en entorno de desarrollo o prueba; no toma decisiones administrativas finales en casos sensibles o sin sustento documental, no garantiza disponibilidad continua ante fallos externos de red o del modelo y no incluye autenticación ni escalado complejo de producción.

## Recorrido de una consulta

```text
[Consulta de entrada]
        |
        v
[Cliente HTTP / disparador] --> envía carga útil al flujo
        |
        v
[n8n (workflow.json)] --> recibe, ordena datos y coordina la ejecución
        |
        v
[Python (processor.py)] --> consulta base documental + solicita a Gemini + valida estado
        |
        +--> Respuesta fundamentada (estado automático)
        +--> Sin evidencia / ambigua / error --> Derivación a revisión humana
```

* **Python:** Lee y prepara las entradas y la documentación de referencia, invoca el transporte HTTP, aplica las reglas de validación y estado del contrato JSON y consolida la salida o derivación.
* **n8n:** Recibe la petición, orquesta los pasos del flujo, gestiona la conexión y credenciales configuradas y devuelve la respuesta o el estado resultante.
* **Gemini:** Genera la redacción de la respuesta apoyándose en la evidencia recuperada y colabora en la clasificación o evaluación de pertinencia según las instrucciones del flujo.

## Decisiones

| Aspecto | Decisión adoptada | Alternativas consideradas y motivo de descarte |
| :--- | :--- | :--- |
| **Estado y clasificación** | Usar estados explícitos para separar respuestas automáticas de derivaciones a revisión humana. | Responder siempre con el modelo sin derivación explícita (riesgo de respuestas sin respaldo) o usar solo reglas fijas por palabras clave (poca flexibilidad). |
| **Fundamentación** | Exigir respaldo en la documentación de referencia antes de responder automáticamente. | Usar solo conocimiento general del modelo (puede inventar políticas o datos institucionales). |
| **Persistencia** | Guardar salidas de ejecución y evidencias en archivos locales de trabajo, sin claves en el repo. | No registrar salidas (dificulta el seguimiento de pruebas y la depuración). |
| **Errores** | Derivar a revisión humana o devolver un error controlado ante fallos o falta de evidencia. | Reintentar indefinidamente en el mismo ciclo (bloquea el flujo y aumenta la latencia). |

## Organización del trabajo
El trabajo se divide entre la configuración del entorno y el flujo en n8n, el desarrollo y las pruebas del procesador en Python y la redacción y actualización de la documentación técnica y de demostración.

* **Actividades y responsabilidades:** Cada integrante asume tareas concretas (entorno y flujo, lógica y pruebas, documentación y presentación) y registra los avances en la bitácora y el repositorio.
* **Revisión entre integrantes:** Antes de dar por cerrado un cambio relevante, otro integrante revisa el código, el flujo o el documento para comprobar claridad, coherencia con el contrato y ausencia de datos sensibles.
