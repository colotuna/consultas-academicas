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
## Limitaciones Conocidas

### Comportamiento del modelo
- **Categoría inconsistente.** En las consultas 014 y 020 (asesoramiento migratorio) el modelo respondió `resolved` con fuente `institucion`, pero asignó `category = fuera_de_alcance`. El status y las fuentes son correctos; la categoría es incoherente. Python no lo detecta porque el contrato no prohíbe esa combinación. Se propuso una regla para el prompt, pero [verificar: no está confirmado que se haya aplicado].
- **No determinismo.** El modelo no siempre devuelve lo mismo. Entre la corrida 1 y la 2 cambió la categoría de la 002 (de `calendario` a `horarios`) y las fuentes de la 009, sin cambios relevantes en el prompt. Las comparaciones antes/después se hicieron con una sola corrida por versión, así que muestran una mejora observada, no demostrada.
- **Las fuentes no se verifican semánticamente.** El nodo Code comprueba que cada fuente sea un identificador válido, pero no que esa sección respalde realmente la respuesta. Esa revisión es manual.
- **Defensa contra inyección de prompt parcial.** La consulta va entre delimitadores y se declara como dato, pero el modelo lee todo como un único texto. Se probó con muy pocos casos (015 y 019). No es una garantía.
- **Sin respuestas parciales.** Si una parte de la consulta requiere revisión, se deriva el conjunto completo (lo exige la especificación). Una consulta con una parte respondible y otra no, termina en `needs_review`.

### Fallos técnicos
- **Intermitencias de Gemini.** Se observaron errores "Service unavailable" que n8n convierte en HTTP 500 (2 de 15 consultas en una corrida). La capa gratuita también puede devolver 429. Python reintenta hasta 3 veces por ejecución; si fallan todas, la consulta queda en `error` hasta la próxima corrida.
- **Motivo de error genérico.** `state.json` guarda "HTTP 500", pero no qué nodo falló. Ese detalle solo está en la pestaña Executions de n8n, y las ejecuciones antiguas pueden borrarse según la retención configurada.
- **Límite de tiempo.** n8n corta los workflows a los 60 s y `call_n8n` espera hasta 90 s. Un workflow lento termina en HTTP 500.

### Diseño y escalabilidad
- **Documentación completa en cada consulta.** No hay RAG: se envía todo `knowledge_base.md` (unos 3 kB) en cada llamada. Es simple y barato con esta base, pero no escala a documentación extensa, y el costo en tokens crece con su tamaño.
- **Base sintética y pequeña.** Se probó con la documentación ficticia del Centro Horizonte y un conjunto reducido de consultas. No hay evidencia sobre otras bases ni sobre volúmenes grandes.
- **Consultas vacías o malformadas.** No existe un estado `invalida`, así que se envían igual a n8n y las deriva el modelo. Consume una llamada a la API.
- **Una consulta finalizada no se reprocesa.** Si se edita el texto de un `.txt` ya `resolved` o `needs_review` conservando el nombre, el programa lo ignora y el resultado guardado queda desactualizado. Para probar otro texto hay que usar un identificador nuevo.
- **Sin ejecución continua.** El procesamiento comienza al ejecutar el programa; no vigila la carpeta (según la consigna).

### Entorno y reproducibilidad
- **Dependencia de nombres en el workflow.** Las expresiones y el nodo Code buscan el nodo por el nombre `Webhook`. Si se renombra, el flujo se rompe.
- **Credenciales no incluidas.** `workflow.json` se exporta sin clave: cada instalación debe crear su credencial de Gemini y seleccionarla en el nodo, y activar el workflow (Production URL `/webhook/consultas`).
- **Cuenta local de n8n por instalación.** No se comparte entre equipos.
- **Codificación en Windows.** Para que la consola muestre bien tildes y ñ hay que forzar UTF-8 (`PYTHONUTF8=1`). El procesador guarda `state.json` en UTF-8 explícito.
- **Modelo y cuota.** Se usa `gemini-3.5-flash-lite` en la capa gratuita. Si no está disponible, hay que consultar antes de sustituirlo.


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

