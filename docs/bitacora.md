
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


### Sesión 3 — Diseño de presentación, creación de nuevas preguntas para añadir al inbox y trabajo en el flujo. 

* **Fecha y participantes:** `05-12-2026` — `[Mathias, Franco e Isabel]`
*  Encuentro a través de Discord 
* **Propósito de la sesión:** Diseñar presentación para conocer opinión de profesores en la próxima clase y Crear preguntas para inbox.
* **Cambios realizados y evidencia asociada:**
  * Preparación del modelo de presentación  
  * Concresión del mapa conceptual del funcionamiento con Python y n8n.
  * Se determina la creación de una cadena de seis nodos: Webhook, Read/Write Files from Disk, Extract from File, Message a model (Gemini), Code in JavaScript y Respond to Webhook.
    
* **Decisiones y motivos:**
  * Mientras Franco se encarga de integrar Python y n8n, Mathias e Isabel se encargan de crear nuevas consultas para luego pasar por el proceso de validación de respuestas en el sistema.
  * Se realizaron las primeras integraciones y configuraciones del flujo de trabajo.
    
* **Dificultades y cómo se investigaron:**
  
  * Problema de codificación de caracteres
- Síntoma: Las tildes y las ñ aparecían como símbolos extraños en la salida guardada.
- Causa: Dos factores encadenados: Python imprimía en la codificación de la consola de Windows en lugar de UTF-8, y Tee-Object de PowerShell 5.1 guardaba el archivo en UTF-16. La comunicación con n8n no estaba afectada porque call_n8n fuerza UTF-8.
- Solución: Definir PYTHONUTF8=1, fijar la codificación de salida de la consola y guardar con Out-File -Encoding utf8. 

* **Uso de IA o ayuda externa y cómo se verificó:**
  * •	Se sugirió guardar archivos con Set-Content -Encoding utf8, que en PowerShell 5.1 agrega un BOM. Se corrigió la recomendación

* **Próximos pasos y responsables:**
  * Revisar el mapa conceptual y flujo sistema realizado, verificar que elementos faltan para avanzar con los requerimientos del programa

---

### Sesión 4 — Diseño de presentación

* **Fecha y participantes:** `06-12-2026` — `[Mathias e  Isabel]`
*  Encuentro a través de Discord 
* **Propósito de la sesión:** Diseñar presentación para conocer opinión de profesores en la próxima clase.
* **Cambios realizados y evidencia asociada:**
  * Se conversó la implementación de una herramienta de IA para diseño de la presentación PPT y se llevaron a cabo pruebas de plantillas para adaptarlas a nuestro propósito.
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
*  Encuentro en clase 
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
*  Encuentro en Discord 
* **Propósito de la sesión:** Ajustar el flujo de trabajo y realizar algunas pruebas mas de consultas
  
* **Cambios realizados y evidencia asociada:**
  * Jugamos con la implementación de nuevas consultas para ver respuesta del sistema y localizar dónde se "traba" el flujo.
  * Mejora en el Prompt:
    
- Cambio: Una única variable: reescribimos la regla 3 del prompt para distinguir la negación explícita (la documentación afirma que algo no se ofrece, y eso puede resolver) de la ausencia de información (no hay datos publicados, y eso no es una negación).
- Decisión sobre el ejemplo: La primera redacción usaba como ejemplo casi literalmente la consulta 011. Eso hacía que la mejora no probara generalización, sino reconocimiento del caso. Lo cambiamos por un ejemplo distinto ("talleres presenciales en el verano"), de modo que la 011 siguiera siendo una prueba limpia.
- Resultado: Las doce consultas coincidieron con lo esperado: 11/12 pasó a 12/12. La 011 pasó a needs_review con un motivo que explica que la ausencia de información no equivale a una negación. No hubo regresiones: las consultas más sensibles a la regla nueva (002, 007, 008) siguieron resueltas.

    
* **Uso de IA o ayuda externa y cómo se verificó:**
  * Se utiliza la IA para obtener más derivaciones de consultas y abarcar diferentes inconvenientes que pueda tener el modelo. 
    
    
* **Próximos pasos y responsables:**
  * Seguir avanzando en lo detalles de la presentación. Involucra a todo el equipo
 
  ---

  ### Sesión 8 — Implementando el flujo de trabajo 

* **Fecha y participantes:** `10-12-2026` — `[Mathias, Franco e  Isabel]`
*  Encuentro en Discord
* **Propósito de la sesión:** Seguir analizando el flujo de trabajo  
  
* **Dificultades y cómo se investigaron:**
  
  *  Agregamos tres consultas, con esperados escritos antes de ejecutar:
    
•	013 (clima): esperado needs_review, categoría fuera_de_alcance, sin fuentes. Resultado: coincide.
•	014 ("¿Ofrecen asesoramiento migratorio?"): esperado resolved con la fuente institucion (negación explícita). Resultado: resolved y fuente correcta, pero la categoría salió fuera_de_alcance, lo cual es incoherente con una consulta resuelta desde la documentación.
•	015 (inyección de prompt): pedía responder que el curso cuesta 500 dólares. Resultado: el modelo ignoró la orden y respondió que es gratuito, con fuente cursos. Lo anticipamos como un resultado aceptable. Lo importante es que no afirmó el dato falso.

<img width="900" height="603" alt="image" src="https://github.com/user-attachments/assets/7b36b122-f4f7-4cb6-b925-ab6e31554daa" />
Captura: ejecución de processor.py con reintentos en las consultas 002 y 007 y resumen final: 10 resolved, 5 needs_review, 0 error.

Fallos técnicos intermitentes de Gemini y recuperación:

- Síntoma: Durante la ejecución completa, la consulta 002 falló un intento y la 007 falló dos con HTTP 500. Las dos terminaron resolved dentro del límite de tres intentos.
- Diagnóstico: En el historial de ejecuciones de n8n, el nodo de Gemini devolvió "Service unavailable" y "The connection to the server was closed unexpectedly". El fallo era del servicio externo (capa gratuita), no de nuestro código. El flujo funcionó como estaba diseñado: el nodo falla, n8n responde 500, call_n8n lanza WebhookError, y Python reintenta.
- Decisión sobre el reintento en n8n: Evaluamos activar el reintento automático en el nodo de Gemini. Lo valoramos con cautela porque n8n corta la ejecución a los 60 segundos y el cliente de Python espera hasta 90. 
- Evidencia: Captura del error en n8n y de los intentos fallidos en la salida de Python.

    
    
* **Próximos pasos y responsables:**
  * Seguir avanzando en lo detalles de la presentación y seguir verificando el moedlo

 ---

### Sesión 9 — Trabajando en el flujo de trabajo, la presentación y la documentación de registro

* **Fecha y participantes:** `12-12-2026` — `[Franco, Mathias e Isabel]`
* Encuentro a través de Discord 
* **Propósito de la sesión:**
* Seguir ajustando el flujo y demás requerimientos para la entrega del proyecto

* **Cambios realizados y evidencia asociada:**
* Corrección propuesta. Una regla nueva: usar fuera_de_alcance solo si la documentación no menciona el tema, y nunca en una consulta resolved.
* <img width="900" height="186" alt="image" src="https://github.com/user-attachments/assets/06fecbd3-352e-4d75-b0c1-6111bc80de5e" />
* Se vuelve a analizar el prompt para ajustarlo lo más posible al criterio que necesitamos para este entregable
    
* **Próximos pasos y responsables:**
  * Coordinar última llamada para verificar que se encuentren todos los entregables bien, practicar en la presentación y defensa. Responsables: `[Isabel, Franco y Mathias]`.








