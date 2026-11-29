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
