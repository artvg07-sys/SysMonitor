# Diario de desarrollo

## BLOQUE 1: Creación de la estructura del proyecto

### Objetivo

Organizar el repositorio antes de implementar funcionalidades.

### Conocimientos

Directorios de Linux, rutas relativas, Git, paquetes de Python y Markdown. No es necesario conocer Flask todavía.

### Implementación

- `app/__init__.py`: identifica el paquete Python.
- `app/templates/`: futuras plantillas HTML.
- `app/static/css/` y `app/static/js/`: futuros estilos y scripts.
- Los archivos `.gitkeep` permiten versionar directorios inicialmente vacíos. Son una convención, no una función especial de Git.
- `tests/test_structure.py`: comprueba la importación del paquete y la existencia de directorios y archivos.
- `requirements.txt`: preparado para declarar dependencias; por ahora solo contiene un comentario.
- `.gitignore`: excluye entornos virtuales, cachés y archivos locales sensibles. No elimina secretos previamente versionados.
- `README.md`, `LICENSE` y `docs/`: presentación, licencia MIT y documentación.

### Comprobaciones

Desde la raíz del repositorio:

```bash
python3 -m compileall -q app tests
python3 -m unittest discover -s tests -v
git status
git log --oneline -3
```

Se esperan tres pruebas correctas (OK). Estas pruebas son estructurales; todavía no validan métricas ni un servidor web.

### Errores frecuentes

| Error | Causa posible | Solución |
|---|---|---|
| No aparece un directorio en GitHub | Git no guarda directorios vacíos | Añadir un archivo como .gitkeep |
| ModuleNotFoundError: app | Ejecutar desde otra ruta | Situarse en la raíz del proyecto |
| python3: command not found | Python 3 no está instalado | Comprobar con python3 --version e instalarlo si falta |
| Archivos sensibles versionados | .gitignore no existía o el archivo ya estaba seguido | Revisar git status y git ls-files; revocar secretos expuestos |
| git push rejected | La rama remota ha avanzado | Revisar el historial y sincronizar sin forzar |

### Siguiente bloque

Recopilación de métricas de CPU, memoria y disco con psutil.

## BLOQUE 2: Desarrollo y comprobación del sistema de monitorización en Python

### Objetivo

Recoger métricas reales de CPU, RAM, disco y sistema y devolverlas como JSON, sin depender todavía de Flask.

### Conocimientos

Funciones, diccionarios, importación de módulos, excepciones, entornos virtuales, JSON y comandos Linux de monitorización.

### Implementación

- `requirements.txt`: fija psutil 7.2.2, versión utilizada en las pruebas.
- `obtener_cpu()`: mide el uso global durante 0.2 segundos y obtiene núcleos físicos y lógicos (pueden ser desconocidos).
- `obtener_memoria()`: usa la memoria disponible, que incluye memoria recuperable; calcula usada como total menos disponible, no como el campo used de psutil.
- `obtener_disco(ruta="/")`: consulta el sistema de archivos de la ruta. El porcentaje de psutil tiene en cuenta el espacio reservado; total no tiene por qué ser usado más libre.
- `obtener_sistema()`: obtiene distribución, kernel, arquitectura y segundos desde el arranque. Si no hay información de distribución, devuelve el nombre del sistema.
- `obtener_metricas()`: agrupa los datos en un diccionario anidado.
- `if __name__ == "__main__"`: permite imprimir JSON desde la terminal sin imprimirlo cuando Flask importe el módulo en el futuro.

Se conservan bytes y segundos como unidades de intercambio; las conversiones visuales se harán en el frontend.

### Comprobaciones

Desde la raíz del proyecto:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m app.monitor
python -m compileall -q app tests
python -m unittest discover -s tests -v
```

Pruebas ejecutadas en un entorno Linux Debian con Python 3.13.5 y psutil 7.2.2: compilación correcta y 9 pruebas superadas (3 estructurales y 6 nuevas, incluyendo una lectura real). La ejecución del módulo también produjo JSON válido. Las pruebas usan datos simulados para comprobar cálculos y datos reales para comprobar rangos y serialización.

Comparar en Ubuntu con `top`, `free -h`, `df -h /`, `lscpu`, `uptime` y `uname -r`. Los datos dinámicos pueden variar entre mediciones. Falta comprobar la instalación y ejecución en el equipo del usuario; el entorno de pruebas ya tenía instalada la dependencia.

### Errores frecuentes

| Error o síntoma | Causa posible | Solución |
|---|---|---|
| ModuleNotFoundError: psutil | Dependencia no instalada en el intérprete activo | Activar .venv y ejecutar python -m pip install -r requirements.txt |
| externally-managed-environment | Python del sistema gestionado por la distribución | Crear y activar un entorno virtual, no forzar pip global |
| No module named app | Ejecución fuera de la raíz | Entrar en SysMonitor y usar python -m app.monitor |
| CPU a 0 % | Sistema inactivo o intervalo de muestreo insuficiente | Repetir la lectura bajo carga; usar un intervalo positivo |
| RAM distinta a free | Métodos de cálculo o instantes diferentes | Comparar total y disponible; revisar unidades |
| FileNotFoundError al consultar disco | Ruta inexistente | Comprobar la ruta con ls y df |
| Métricas inesperadas en Docker | El contenedor tiene una visión distinta del sistema | Validar anfitrión y contenedor en el bloque 9 |

### Siguiente bloque

Crear el servidor web con Flask e importar las funciones del módulo sin duplicar la lógica.

## BLOQUE 3: Creación del servidor web con Flask

### Objetivo

Mostrar las métricas en una página web local, reutilizando el módulo de monitorización del bloque 2.

### Conocimientos

HTTP, GET, rutas, puertos, localhost, importación de funciones, plantillas Jinja y códigos de respuesta HTTP.

### Implementación

- `requirements.txt`: incorpora Flask 3.1.3; se conserva psutil 7.2.2.
- `app/app.py`: crea la aplicación Flask y define las rutas mediante decoradores.
- `/`: recoge métricas con obtener_metricas() y las pasa a render_template().
- `/health`: devuelve texto OK y estado 200 sin recopilar métricas. Es una comprobación de respuesta, no una prueba completa del sistema.
- `app/templates/index.html`: muestra datos del diccionario mediante expresiones Jinja. El valor disponible de RAM se convierte a GiB (bytes / 1024³).
- `tests/test_app.py`: cinco pruebas HTTP para la página con métricas simuladas, salud, ruta inexistente, método no permitido y página con métricas reales.

Se utiliza el servidor de desarrollo, ligado a 127.0.0.1:5000 y sin debug. El diseño visual, la API REST de métricas y la actualización automática quedan para bloques posteriores.

### Comprobaciones

Con el entorno virtual existente activado, desde la raíz:

```bash
python -m pip install -r requirements.txt
python -m compileall -q app tests
python -m unittest discover -s tests -v
python -m app.app
```

En otra terminal, mientras Flask se ejecuta:

```bash
curl -i http://127.0.0.1:5000/health
curl -i http://127.0.0.1:5000/
curl -i http://127.0.0.1:5000/no-existe
curl -i -X POST http://127.0.0.1:5000/
```

Se esperan los estados 200, 200, 404 y 405 respectivamente, y 14 pruebas automatizadas correctas en total. El entorno de trabajo no dispone de Flask y no permite instalarlo; las cinco pruebas HTTP y el arranque real quedan pendientes de comprobar en Ubuntu. No se presentan resultados HTTP como ejecutados.

Validación realizada antes del commit: sintaxis de los módulos Python correcta; las nueve pruebas anteriores pasan en una reproducción local de la estructura (las pruebas estructurales solo verifican existencia). Jinja 3.1.6 renderiza la plantilla con datos simulados y reales, muestra correctamente núcleos desconocidos y escapa texto HTML. Los hashes Git de los ocho archivos de código, pruebas, plantilla y dependencias coinciden con el árbol preparado para subir.

### Errores frecuentes

| Error o síntoma | Causa posible | Solución |
|---|---|---|
| ModuleNotFoundError: flask | Falta instalar Flask en el entorno activo | Activar .venv e instalar requirements.txt |
| TemplateNotFound: index.html | Plantilla ausente o fuera de app/templates | Revisar ruta y nombre |
| Address already in use | Puerto 5000 ocupado | Consultar ss -ltnp y detener el servicio si corresponde o usar otro puerto |
| Connection refused | Servidor detenido o puerto equivocado | Ejecutar python -m app.app y consultar la URL correcta |
| 404 Not Found | Ruta sin registrar | Revisar los decoradores y la URL |
| 500 Internal Server Error | Excepción dentro de la aplicación | Consultar la terminal y revisar el traceback |
| Los datos no cambian solos | Se renderizan en cada petición | Recargar; se implementará la actualización automática más adelante |

### Siguiente bloque

Crear una API REST para que JavaScript pueda pedir las métricas como JSON sin recargar la página completa.

## BLOQUE 4: Creación y validación de la API REST

### Objetivo

Exponer las métricas mediante HTTP y JSON para que otras aplicaciones y el futuro frontend puedan solicitarlas sin recargar todo el HTML.

### Conocimientos

API, REST, recursos, endpoints, GET, Content-Type, códigos HTTP, jsonify, diccionarios, funciones como argumentos y caché HTTP.

### Implementación

- Se conserva el motor de monitorización, las rutas / y /health, y las dependencias del bloque anterior.
- Cinco rutas GET: /api/metricas, /api/cpu, /api/memoria, /api/disco y /api/sistema.
- Cada ruta utiliza la función correspondiente del módulo monitor.py. Las rutas individuales no necesitan recoger todas las métricas.
- La función respuesta_metricas recibe una función como argumento (sin paréntesis al pasarla) y la llama mediante obtener(). jsonify genera una respuesta JSON con Content-Type: application/json.
- Si se produce OSError o psutil.Error, se registra el error y se devuelve HTTP 503 con un mensaje genérico, sin enviar la traza al cliente. No se ocultan errores de programación inesperados.
- Cache-Control: no-store evita almacenar las respuestas de métricas. Los datos se recogen en cada consulta.
- Las rutas desconocidas y los métodos no admitidos devuelven 404 y 405 mediante el comportamiento por defecto de Flask (HTML).
- Se conserva el acceso local en 127.0.0.1:5000 y debug desactivado; la API todavía no tiene autenticación.

### Comprobaciones

Con el entorno virtual existente activado y desde la raíz:

```bash
python -m compileall -q app tests
python -m unittest discover -s tests -v
python -m app.app
```

En otra terminal:

```bash
curl -i http://127.0.0.1:5000/api/metricas
curl -i http://127.0.0.1:5000/api/cpu
curl -i http://127.0.0.1:5000/api/memoria
curl -i http://127.0.0.1:5000/api/disco
curl -i http://127.0.0.1:5000/api/sistema
curl -i -X POST http://127.0.0.1:5000/api/metricas
curl -i http://127.0.0.1:5000/api/no-existe
```

Se esperan cinco respuestas 200 con JSON, una 405 y una 404. tests/test_api.py añade nueve pruebas (cinco endpoints simulados, métricas reales, métodos y rutas, errores de monitorización y actualización entre peticiones). Se esperan 23 pruebas en total.

Validación real del bloque 4: sintaxis de app.py y test_api.py correcta; las seis pruebas de monitor.py pasan en Linux con psutil 7.2.2, y la salida del módulo es JSON válido. Flask sigue sin estar disponible en el entorno de ejecución y no se pudo instalar Flask 3.1.3, por lo que las pruebas HTTP nuevas y la suite completa quedan pendientes de ejecución en Ubuntu. El usuario confirmó el funcionamiento del bloque 3 antes de comenzar este bloque.

### Errores frecuentes

| Error o síntoma | Causa posible | Solución |
|---|---|---|
| 404 Not Found | Ruta mal escrita o servidor antiguo | Revisar URL y reiniciar Flask tras git pull |
| 405 Method Not Allowed | Usar POST para una consulta GET | Emplear GET |
| 503 Service Unavailable | Fallo previsto al recoger métricas | Revisar el registro de Flask y permisos o recursos |
| JSON incorrecto o respuesta HTML | Consultar la página / en lugar de la API, o recibir un error HTTP | Revisar estado y Content-Type con curl -i |
| TypeError: objeto no serializable | Introducir tipos no compatibles con JSON | Transformarlos en diccionarios, listas o valores básicos |
| Connection refused | Flask no escucha en el puerto | Arrancar python -m app.app |
| Los valores apenas cambian | Carga estable o redondeo de la medición | Comparar varias consultas bajo carga normal |

### Siguiente bloque

Diseñar el panel web con HTML y CSS, conservando el acceso a la API para su actualización dinámica posterior.
