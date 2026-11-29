# SysMonitor

Panel web de monitorización de sistemas Linux.

Proyecto educativo de administración de sistemas y DevOps, desarrollado por bloques.

## Estado actual

Bloque 1: estructura inicial. Todavía no existe un servidor web ni se recopilan métricas.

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

## Comprobación inicial (Linux, Python 3)

Desde la raíz del proyecto:

```bash
python3 -m compileall -q app tests
python3 -m unittest discover -s tests -v
```

No es necesario instalar dependencias en este bloque.

## Documentación

- [Arquitectura](docs/arquitectura.md)
- [Diario de desarrollo](docs/desarrollo.md)

## Licencia

MIT. Consulta [LICENSE](LICENSE).
