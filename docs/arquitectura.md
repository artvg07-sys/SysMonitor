# Arquitectura de SysMonitor

## Diseño previsto

Sistema Linux → psutil → módulos Python → Flask/API JSON → navegador.

Los módulos de monitorización recogerán información del sistema, Flask la expondrá y JavaScript actualizará el panel. Las alertas tendrán su propio módulo.

## Decisiones iniciales

- Separar lógica, interfaz, pruebas y documentación.
- Desarrollar y comprobar primero en Linux sin Docker.
- Incorporar dependencias según se necesiten.
- Evitar permisos elevados y exposición pública de las métricas.
- Distinguir métricas del anfitrión y del contenedor durante el bloque Docker.

## Estado del bloque 2

`app/monitor.py` implementa funciones independientes para CPU, memoria, disco y sistema. `obtener_metricas()` agrupa sus diccionarios en una estructura compatible con JSON. Los tamaños se expresan en bytes y la actividad en segundos; el frontend podrá formatearlos sin alterar las métricas originales.

## Estado del bloque 3

`app/app.py` recibe peticiones HTTP. La ruta `/` llama a `obtener_metricas()` y pasa el diccionario a la plantilla `app/templates/index.html`, que Jinja convierte en HTML. La ruta `/health` verifica que el servidor responde sin recopilar métricas. El servidor de desarrollo escucha en 127.0.0.1:5000 sin debug. No se expone a otras máquinas.

La API de métricas JSON, el diseño definitivo, la red, los servicios, las alertas y Docker todavía están pendientes.
