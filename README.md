# SysMonitor

Panel web de monitorización de sistemas Linux.

Proyecto educativo de administración de sistemas y DevOps, desarrollado por bloques.

## Estado actual

Bloque 3: servidor web local con Flask. La página inicial muestra CPU, memoria, disco y sistema; todavía no hay API de métricas ni actualización automática.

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

## Servidor web (desarrollo local)

Con el entorno virtual activado y las dependencias instaladas:

```bash
python -m app.app
```

Abre `http://127.0.0.1:5000/` en el navegador. Recarga para actualizar las métricas. La ruta `/health` devuelve `OK` si el servidor responde; no comprueba todos los recursos. Para detenerlo, pulsa Ctrl+C. El servidor escucha únicamente en la interfaz local y no es adecuado para producción.

## Documentación

- [Arquitectura](docs/arquitectura.md)
- [Diario de desarrollo](docs/desarrollo.md)

## Licencia

MIT. Consulta [LICENSE](LICENSE).
