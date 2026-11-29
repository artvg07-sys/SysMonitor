# SysMonitor

Panel web de monitorización de sistemas Linux.

Proyecto educativo de administración de sistemas y DevOps, desarrollado por bloques.

## Estado actual

Bloque 2: monitorización local de CPU, memoria, disco y sistema. Los datos se muestran como JSON en la terminal. Todavía no existe un servidor web.

## Objetivos

- Consultar CPU, memoria, disco y red con Python y psutil.
- Exponer métricas mediante Flask y una API REST.
- Visualizar datos y alertas en un panel web.
- Preparar un despliegue local con Docker Compose.

## Estructura

- `app/`: aplicación Python y recursos web.
- `tests/`: pruebas automatizadas.
- `docs/`: arquitectura y diario de desarrollo.
- `requirements.txt`: dependencias de Python.

## Instalación y comprobación (Linux, Python 3.10 o superior)

Desde la raíz del proyecto (en Ubuntu, instala `python3-venv` si falta):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m app.monitor
python -m compileall -q app tests
python -m unittest discover -s tests -v
```

Las métricas corresponden al entorno donde se ejecuta Python. El disco consultado es el sistema de archivos montado en `/`.

## Documentación

- [Arquitectura](docs/arquitectura.md)
- [Diario de desarrollo](docs/desarrollo.md)

## Licencia

MIT. Consulta [LICENSE](LICENSE).
