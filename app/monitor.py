"""Recopila métricas del sistema sin depender de Flask."""

import json
import platform
import time

import psutil


def obtener_cpu():
    return {
        "porcentaje": psutil.cpu_percent(interval=0.2),
        "nucleos_fisicos": psutil.cpu_count(logical=False),
        "nucleos_logicos": psutil.cpu_count(logical=True),
    }


def obtener_memoria():
    memoria = psutil.virtual_memory()
    return {
        "total_bytes": memoria.total,
        "usada_bytes": memoria.total - memoria.available,
        "disponible_bytes": memoria.available,
        "porcentaje": memoria.percent,
    }


def obtener_disco(ruta="/"):
    disco = psutil.disk_usage(ruta)
    return {
        "ruta": ruta,
        "total_bytes": disco.total,
        "usado_bytes": disco.used,
        "libre_bytes": disco.free,
        "porcentaje": disco.percent,
    }


def obtener_sistema():
    try:
        distribucion = platform.freedesktop_os_release().get("PRETTY_NAME", platform.system())
    except OSError:
        distribucion = platform.system()
    return {
        "sistema": platform.system(),
        "distribucion": distribucion,
        "kernel": platform.release(),
        "arquitectura": platform.machine(),
        "tiempo_activo_segundos": max(0, int(time.time() - psutil.boot_time())),
    }


def obtener_metricas():
    return {
        "cpu": obtener_cpu(),
        "memoria": obtener_memoria(),
        "disco": obtener_disco(),
        "sistema": obtener_sistema(),
    }


if __name__ == "__main__":
    print(json.dumps(obtener_metricas(), indent=4, ensure_ascii=False))
