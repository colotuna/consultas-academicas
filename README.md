# Asistente Automatizado con IA diseñado para centro educativo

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

Esta guía permite montar el proyecto en una computadora donde no existe nada previo. Todos los pasos parten del repositorio clonado: sin él no hay proyecto, porque el workflow, la base de conocimiento, las consultas y el procesador viven en él.

### Requisitos previos

| Requisito | Detalle |
|---|---|
| Git | Para clonar el repositorio por HTTPS. Si el repositorio es privado, hace falta una cuenta de GitHub con acceso a él |
| Docker con Compose v2 | En Windows y macOS, Docker Desktop. Debe estar **iniciado** antes de seguir |
| Python 3.11 o posterior | Verifique con `python --version` (Windows) o `python3 --version` (Linux y macOS) |
| API key de Gemini | Propia, de la capa gratuita: https://aistudio.google.com/apikey |
| Conexión a Internet | Para descargar la imagen de n8n y llamar a Gemini |

Notas:

- **No hay dependencias de Python que instalar**: `processor.py` usa solo la biblioteca estándar. No existe `requirements.txt` ni hace falta un entorno virtual ni un archivo `.env`.
- **La clave de Gemini no se guarda en ningún archivo del repositorio**: se carga únicamente como credencial dentro de n8n (paso 4).
- En **Windows** use **PowerShell**. No use la terminal `wsl` ni la distribución `docker-desktop` de WSL: ahí los comandos de Docker no funcionan y Python no existe.
- En Linux y macOS reemplace `python` por `python3`.

### 1. Clonar el repositorio y entrar en la carpeta

```text
git clone https://github.com/colotuna/consultas-academicas.git
cd consultas-academicas
```

**Todos los comandos siguientes se ejecutan desde esta carpeta (la raíz del repositorio)**, porque la configuración usa rutas relativas (`inbox/`, `data/state.json`). Verifique que están los archivos necesarios:

```text
dir          # Windows (PowerShell)
ls           # Linux y macOS
```

Debe ver, como mínimo: `compose.yaml`, `processor.py`, `http_client.py`, `config.example.json`, `workflow.json` y las carpetas `knowledge/`, `inbox/` y `docs/`. Si falta alguno, el clon está incompleto.

### 2. Levantar n8n con Docker

Con Docker Desktop iniciado:

```text
docker compose up -d --wait
docker compose ps
```

Verifique la versión y que la base de conocimiento esté montada dentro del contenedor:

```text
docker compose exec n8n n8n --version
docker compose exec n8n ls -l /files/knowledge/knowledge_base.md
```

Debe mostrar la versión **2.46.5** y el archivo `knowledge_base.md`. La primera vez la descarga de la imagen puede tardar unos minutos.

### 3. Crear la cuenta local de n8n

Abra http://localhost:5678 y cree la cuenta de propietario con cualquier email y contraseña. Esa cuenta existe solo en esta instalación y no tiene relación con Google.

### 4. Crear la credencial de Gemini

1. En n8n, elija **Create → Credential** y busque **Google Gemini(PaLM) API**.
2. Deje el **Host** por defecto (`https://generativelanguage.googleapis.com`) y pegue su **API Key**.
3. Guarde. Debe indicar que la conexión se probó correctamente.

### 5. Importar y publicar el workflow

1. Cree un workflow nuevo y vacío.
2. Abra el menú **⋯** del workflow y elija **Import → From file**; seleccione `workflow.json` del repositorio.
3. Abra el nodo **Message a model** y **seleccione la credencial** creada en el paso 4. El archivo no incluye credenciales, por eso queda sin resolver hasta que la elija.
4. Guarde (Ctrl+S) y **publique** el workflow, de modo que figure como *Published*.

No cambie el nombre del nodo **Webhook** ni su path `consultas`: el prompt y el nodo de código los referencian. La URL de producción resultante es `http://localhost:5678/webhook/consultas`, la misma que trae `config.example.json`, así que **no hace falta crear ni copiar ningún archivo de configuración**.

Modelo usado: `gemini-3.5-flash-lite`. Si no está disponible en su cuenta, consulte al mentor antes de sustituirlo.

### 6. Ejecutar el procesador

**Windows (PowerShell):**

```powershell
$env:PYTHONUTF8 = "1"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
python processor.py
```

**Linux y macOS:**

```bash
python3 processor.py
```

El programa lee cada `inbox/consulta_*.txt`, la envía a n8n, valida la respuesta y guarda el resultado en `data/state.json` (la carpeta `data/` se completa al ejecutar). Al final imprime un resumen con la cantidad de consultas `resolved`, `needs_review`, `error` y omitidas.

### 7. Comprobar que funcionó

- El resumen no debe mostrar consultas en `error`. Algún reintento transitorio durante la ejecución (HTTP 500 de Gemini) es normal si finalmente se recupera.
- Abra `data/state.json`: cada consulta tiene `status`, `category`, `answer` o `reason`, y `sources`.
- Ejecute `python processor.py` otra vez: las consultas finalizadas deben aparecer como **omitidas** y no se llama a n8n.

Los resultados esperados para contrastar están en [`docs/pruebas.md`](docs/pruebas.md).

### Detener y retomar

```text
docker compose stop
docker compose up -d --wait
```

El volumen conserva la cuenta, la credencial y el workflow. **No use `docker compose down -v`**: elimina esos datos.

### Si algo falla

| Síntoma | Causa probable | Solución |
|---|---|---|
| `failed to connect to the docker API` | Docker Desktop no está iniciado | Abrirlo y esperar a que el motor esté corriendo; verificar con `docker info` |
| Mensaje sobre la distribución `docker-desktop` de WSL | Terminal equivocada | Usar PowerShell, sin entrar con `wsl` |
| `HTTP 404` en todas las consultas | Workflow no publicado o path distinto de `consultas` | Publicar el workflow y revisar el path del nodo Webhook |
| `HTTP 500` en todas las consultas | Credencial sin seleccionar en **Message a model** o clave inválida | Seleccionar la credencial y revisar la clave |
| `HTTP 500` en algunas | Fallo transitorio de Gemini | El procesador reintenta. Si quedan en `error`, vuelva a ejecutar. El detalle está en **Executions** de n8n |
| Tildes o ñ ilegibles | Codificación de la consola | Ejecutar los comandos de codificación del paso 6 |
| `Repository not found` o error de autenticación al clonar | El repositorio es privado y la cuenta no tiene acceso, o la URL es incorrecta | Pedir acceso al repositorio, iniciar sesión con un token de acceso personal y revisar la URL |
| `No such file or directory` al ejecutar | Se está fuera de la raíz del repositorio | Hacer `cd` a la carpeta clonada |
| El puerto 5678 está ocupado | Otro programa lo usa | Cerrarlo; consulte al mentor antes de cambiar el puerto |
| Código de salida 2 y mensaje de estado corrupto | `data/state.json` dañado | Restaurar una copia o renombrarlo; el programa no lo sobrescribe |

---

## Enlaces de documentación

* [Diseño](docs/diseno.md)
* [Bitácora](docs/bitacora.md)
* [Pruebas](docs/pruebas.md)
