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
