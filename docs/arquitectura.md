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

Esta arquitectura es una planificación; el bloque 1 solo establece la estructura.
