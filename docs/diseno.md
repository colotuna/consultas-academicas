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

---

## Uso responsable de IA

### Datos
* **Documentación y consultas:** El sistema utiliza la base documental de referencia y las consultas de entrada del proyecto como contexto para Gemini (sin entrenar ni ajustar pesos del modelo).
* **Ambigüedades, vacíos y limitaciones:** Pueden existir consultas incompletas, redactadas de forma coloquial o con distintos giros, así como vacíos o redacciones ambiguas en la documentación de referencia que afecten la precisión o cobertura de las respuestas.
* **Reconocimiento de información insuficiente:** Ante falta de respaldo documental claro o ambigüedad, el criterio del flujo busca evitar respuestas sin sustento y derivar el caso a revisión humana, en línea con los escenarios registrados en `docs/pruebas.md`.

### Herramientas y procesos
* **Tecnologías, modelo y fuentes:** Integración de Python, n8n y un modelo Gemini apoyada en la documentación del proyecto y las definiciones técnicas del repositorio.
* **Decisiones, verificación y evidencias:** Las decisiones de diseño, cambios de enfoque y criterios de validación se apoyan en las evidencias de ejecución y los resultados documentados en `docs/pruebas.md` y en el historial registrado en `docs/bitacora.md`, verificando salidas y evitando duplicar en este apartado el detalle ya asentado en esos archivos.

### Seguridad y privacidad
* **Flujo de datos y almacenamiento local:** Solo se envían al flujo y al modelo los datos necesarios para procesar la consulta y su contexto, conservando localmente la configuración de trabajo y las evidencias del entorno.
* **Claves, revisión de entregas y datos reales:** Las credenciales se mantienen fuera del repositorio mediante archivos de ejemplo/configuración local; antes de cada commit o entrega se revisan archivos, capturas y salidas para no exponer secretos ni datos sensibles. Si se incorporaran datos reales de personas o trámites, aumentarían los riesgos de privacidad, exposición de datos personales y daño ante una respuesta incorrecta o mal derivada.

### Funcionalidades y limitaciones
* **Alcance y derivación humana:** El sistema está acotado a responder consultas respaldadas en su base documental y a señalar cuándo corresponde derivar a revisión humana cuando el caso excede el respaldo disponible o requiere criterio humano.
* **Variaciones de consulta y comunicación de límites:** Las consultas ambiguas, incompletas o formuladas de distintas maneras pueden requerir normalización o derivación; a quien utilice la herramienta se le debe comunicar claramente que las respuestas automáticas dependen de la documentación disponible y que los casos dudosos o sensibles pasan a revisión humana.

### Análisis y propuestas de mejora
* **Riesgos, consecuencias y personas afectadas:**
  * *Respuesta sin respaldo suficiente o ante consulta ambigua:* podría entregar información incompleta o imprecisa, afectando principalmente a estudiantes o personas que consultan sobre trámites o requisitos.
  * *Derivación excesiva o errónea:* podría demorar respuestas simples o dejar sin derivar un caso que sí necesita atención humana, afectando tanto a quienes consultan como al personal que revisa.
  * *Fallas técnicas o exposición inadvertida de información:* interrupciones en n8n/Python/Gemini o descuidos en archivos y capturas afectarían la continuidad del prototipo y la confidencialidad de los datos.
* **Fundamento:** Este análisis se apoya en la estructura de decisiones del diseño, los casos y observaciones de `docs/pruebas.md` y las decisiones y registros de `docs/bitacora.md`.
* **Medidas implementadas vs. mejoras pendientes:**
  * *Implementadas:* Separación de roles entre Python, n8n y Gemini; exigencia de respaldo documental y camino de derivación humana; resguardo de credenciales fuera del repositorio y revisión de archivos antes de publicar.
  * *Mejoras pendientes:* Ampliar y refinar los casos de prueba en `docs/pruebas.md` para cubrir más variantes de redacción y casos borde, ajustar criterios de derivación a partir de resultados observados y fortalecer controles de validación de entrada y salida.










