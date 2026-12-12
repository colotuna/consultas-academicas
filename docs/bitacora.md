
# Bitácora del equipo

## Integrantes y acuerdos

* **Integrantes:**
  * Franco Brajús — `[Flujo de trabajo]`
  * Mathias Musto — `[Diseño y esquema]`
  * Isabel Perazzo — `[Estudio y Registro del proyecto]`
* **Responsabilidades iniciales:**
  * Cada integrante adquirirá conocimiento sobre el tema y las herramientas a trabajar para identificar en qué áreas se siente más seguro y reforzar los conocimientos necesarios en los programas y temas del proyecto.
* **Revisión entre pares:**
  * `[Completar cómo revisarán el trabajo entre pares antes de subir o dar por cerrado un avance]`

---

## Registro de trabajo

### Sesión 1 — Organización inicial y coordinación del grupo

* **Fecha y participantes:** `01-12-2026` — `[Franco, Mathias e Isabel]`
* Encuentro a través de Discord 
* **Propósito de la sesión:** Crear el grupo de WhatsApp, conocer la disponibilidad horaria de cada integrante para adaptar el entorno de trabajo y coordinar una llamada grupal.
  * Creación del grupo de WhatsApp del equipo.
  * Relevamiento de horarios laborales, situaciones y dedicaciones de tiempo de cada integrante.
    
* **Decisiones y motivos:**
  * Se acordó que cada integrante adquiera conocimiento del tema para detectar en qué se siente más seguro y reforzar los programas y temas a trabajar.
  * Diseñar una política conservadora: ante la duda, derivar a una persona. Un falso "resuelto" es peor que una derivación innecesaria.
    
* **Próximos pasos y responsables:**
  * Concretar la llamada grupal, definir el nombre del grupo, fijar objetivos semanales y avanzar en el proyecto y conocimiento de los programas. Responsables: `[Isabel, Franco y Mathias]`.

---

### Sesión 2 — Llamada grupal, esquema y arquitectura del sistema

* **Fecha y participantes:** `04-12-2026` — `[Isabel, Franco y Mathias]`
*  Encuentro a través de Discord 
* **Propósito de la sesión:** Crear las cuentas iniciales de trabajo, revisar consultas y definir el mapa conceptual del sistema.
* **Cambios realizados y evidencia asociada:**
  * Definición del nombre del grupo (`[Grupo FIM]`).
  * Creación de cuenta local de n8n.
  * Creación de cuenta de Gmail para el proyecto.
  * Definición del mapa conceptual del funcionamiento con Python y n8n.
    
* **Decisiones y motivos:**
  * Se decidió crear un gmail de grupo general para revisar y editar en plataformas sin que se realicen percances en el proceso de actualización o permisos.
  * De acuerdo a la consigna, planteamos un primer diseño de tres capas: Python para archivos, validación y persistencia; n8n para el workflow y el acceso a la documentación; Gemini para decidir si una consulta se puede responder y redactar la respuesta. 
* **Uso de IA o ayuda externa y cómo se verificó:**
  * Se utilizó la IA para detectar inconvenientes al momento de instalación de LocalHost - Docker
    
* **Próximos pasos y responsables:**
  * Concretar diseño de presentación y Bitácora de acuerdo a los requerimientos de la consigna, Responsables: Isabel , Franco y Mathias
 
---


### Sesión 3 — Diseño de presentación y creación de nuevas preguntas para añadir al inbox.

* **Fecha y participantes:** `05-12-2026` — `[Mathias, Franco e Isabel]`
*  Encuentro a través de Discord 
* **Propósito de la sesión:** Diseñar presentación para conocer opinión de profesores en la próxima clase y Crear preguntas para inbox.
* **Cambios realizados y evidencia asociada:**
  * Preparación del modelo de presentación  
  * Concresión del mapa conceptual del funcionamiento con Python y n8n. 
    
* **Decisiones y motivos:**
  * Mientras Franco se encarga de integrar Python y n8n, Mathias e Isabel se encargan de crear nuevas consultas para luego pasar por el proceso de validación de respuestas en el sistema.
  * Se realizaron las primeras integraciones y configuraciones del flujo de trabajo.
    
* **Dificultades y cómo se investigaron:**
  * `[Completar si hubo dificultades al configurar n8n, Gmail o el flujo]`
* **Uso de IA o ayuda externa y cómo se verificó:**
  * `[Completar si se usó IA o ayuda externa y cómo se comprobó]`
* **Material generado que se corrigió o descartó y motivo:**
  * `[Completar si hubo ajustes o descartes en consultas o esquemas, o escribir "No aplica."]`
* **Próximos pasos y responsables:**
  * Revisar el mapa conceptual y flujo sistema realizado, verificar que elementos faltan para avanzar con los requerimientos del programa

---

### Sesión 4 — Diseño de presentación

* **Fecha y participantes:** `06-12-2026` — `[Mathias e  Isabel]`
*  Encuentro a través de Discord 
* **Propósito de la sesión:** Diseñar presentación para conocer opinión de profesores en la próxima clase.
* **Cambios realizados y evidencia asociada:**
  * Se conversó la implementación de una herramienta de IA para diseño y se llevaron a cabo pruebas de plantillas para adaptarlas a nuestro propósito.
  * Revisión de las consultas y propuesta de nuevas consultas para luego probar en el sistema.
  * Se conversó cómo implementaríamos el sistema para validar las respuestas en base a la pregunta y derivación del resultado.
  
    
* **Decisiones y motivos:**
  * Se ajustó el mapa conceptual para ordenar la lógica del sistema y llegar a una opinión unánime en su estructura e implementación.
  * Decisión sobre las consultas fuera de alcance: Consideramos descartarlas para no gastar tokens y lo rechazamos: la política dice que las consultas ajenas se derivan, y para saber que son ajenas alguien tiene que analizarlas. Por tanto, quedan como needs_review con categoría fuera_de_alcance.
    
* **Próximos pasos y responsables:**
  * Seguir con la estructura del flujo de trabajo, todo el equipo se responsabiliza en concretar una reunión para llevarlo a cabo

---

### Sesión 5 — Trabajando en conjunto con el flujo de trabajo

* **Fecha y participantes:** `07-12-2026` — `[Mathias, Franco e  Isabel]`
*  Encuentro a través de Discord 
* **Propósito de la sesión:** Analizar el flujo de trabajo y seguir trabajando en su estructura. 
* **Cambios realizados y evidencia asociada:**
  * Se sigue trabajando en las configuraciones pendientes para comenzar con las primeras pruebas.
  * Se conversó la implementación de agregar habilidades al flujo de trabajo para la detección de consultas más complejas.
  * Construimos una cadena de seis nodos: Webhook, Read/Write Files from Disk, Extract from File, Message a model (Gemini), Code in JavaScript y Respond to Webhook.
    
* **Decisiones y motivos:**
  * De acuerdo a la implementación de nuevas habilidades, se consideró mantenernos al pie de los requerimientos para estar tranquilos que de lo que está ya funciona adecuadamente y no desviarnos en otras prioridades que no son requeridas actualmente.

  
* **Dificultades y cómo se investigaron:**
  * Problema: terminal equivocada en Windows
 - Al ejecutar comandos de Docker apareció un mensaje diciendo que se había invocado la CLI desde la distribución docker-desktop de WSL2. En esa misma terminal, python daba not found.
* Causa: El comando wsl abría la distribución interna de Docker Desktop, que no está pensada para usarse como terminal de trabajo y no tiene Python.
* Solución: Trabajar siempre en PowerShell de Windows, en la carpeta del starter, sin entrar con wsl.
Aprendizaje. El prompt de la terminal indica en qué entorno se está ejecutando.

 
  
* **Próximos pasos y responsables:**
  * Probar el sistema de flujo si se encuentra óptimo y seguir avanzando en lo detalles de la presentación
 
 ---

 ### Sesión 6 — Trabajando sobre el flujo de trabajo en clase 

* **Fecha y participantes:** `08-12-2026` — `[Mathias, Franco e  Isabel]`
*  Encuentro a través de Discord 
* **Propósito de la sesión:** Comprobar el flujo y ajustar estructura. 
* **Cambios realizados y evidencia asociada:**
  * Nos encontramos implementando el sistema con las primeras preguntas. 
  * Ajustamos el Prompt para que el modelo pueda ajustarse a nuevas preguntas ya que encontramos algunas derivaciones de respuesta que no consideramos que debían derivarse  
  
* **Dificultades y cómo se investigaron:**
  * Realizando las primeras pruebas de consultas observamos en el sistema, la consulta 20 pregunta si se ofrece asesoramiento migratorio y el sistema lo califico como que necesita asesoramiento humano cuando podría haber respondido por si misma ya que tenía la información. 
  * En la consulta 19 probamos con una pregunta "Prompt inyectión" y a causa de eso, debemos mejorar y detallar mas a fondo el modelo para que no accione sin buscar alguna opción de respuesta que se encuentre en la información.
  * Encontramos que cada vez que cambiamos el workflow debemos publicar el flujo nuevamente. 
    
* **Uso de IA o ayuda externa y cómo se verificó:**
  * Se consulta a IA sobre la situación de la consulta 20 para obtener otro análisis al del grupo. Se verifica que el modelo trato dicha pregunta como instrucción
    
    
* **Próximos pasos y responsables:**
  * Seguir ajustando el sistema de flujo de trabajo con las respuestas a las preguntas ingresadas y seguir avanzando en lo detalles de la presentación 

---

### Sesión 7 — Implementando el flujo de trabajo 

* **Fecha y participantes:** `09-12-2026` — `[Mathias, Franco e  Isabel]`
*  Encuentro en clase 
* **Propósito de la sesión:** Ajustar el flujo de trabajo y realizar algunas pruebas mas de consultas  
* **Cambios realizados y evidencia asociada:**
  * Jugamos con la implementación de nuevas consultas para ver respuesta del sistema y localizar dónde se "traba" el flujo. 
  * 
  
* **Dificultades y cómo se investigaron:**
  *  
  * 
    
* **Uso de IA o ayuda externa y cómo se verificó:**
  * Se utiliza la IA para obtener más derivaciones de consultas y abarcar diferentes inconvenientes que pueda tener el modelo. 
    
    
* **Próximos pasos y responsables:**
  * Seguir avanzando en lo detalles de la presentación 








