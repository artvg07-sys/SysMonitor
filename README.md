# SysMonitor

Panel web de monitorización de sistemas Linux.

Proyecto educativo de administración de sistemas y DevOps, desarrollado por bloques.

## Estado actual

Bloque 4: servidor web local y API REST de consulta de métricas JSON. La página HTML todavía requiere recarga manual.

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

## API REST (solo lectura)

Con el servidor iniciado en 127.0.0.1:5000:

| Método | Ruta | Respuesta |
|---|---|---|
| GET | /api/metricas | CPU, memoria, disco y sistema |
| GET | /api/cpu | CPU |
| GET | /api/memoria | RAM |
| GET | /api/disco | Sistema de archivos raíz |
| GET | /api/sistema | Distribución, kernel, arquitectura y actividad |

```bash
curl -i http://127.0.0.1:5000/api/metricas
curl -s http://127.0.0.1:5000/api/cpu | python3 -m json.tool
```

Las consultas correctas devuelven 200 y application/json. Un fallo de recopilación previsto devuelve 503 con un mensaje JSON genérico. Se envía Cache-Control: no-store para las respuestas de métricas. Los errores 404 y 405 mantienen el comportamiento predeterminado de Flask (HTML). La API no dispone todavía de autenticación; conservar el acceso local. No hay nuevas dependencias.

## Documentación

- [Arquitectura](docs/arquitectura.md)
- [Diario de desarrollo](docs/desarrollo.md)

## Licencia

MIT. Consulta [LICENSE](LICENSE).
