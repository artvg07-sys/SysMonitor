"""Pruebas de métricas simuladas y de una lectura real del sistema."""

import json
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from app import monitor


class TestMonitor(unittest.TestCase):
    def test_cpu(self):
        with patch("app.monitor.psutil.cpu_percent", return_value=25.5) as porcentaje:
            with patch("app.monitor.psutil.cpu_count", side_effect=[4, 8]):
                self.assertEqual(monitor.obtener_cpu(), {
                    "porcentaje": 25.5, "nucleos_fisicos": 4, "nucleos_logicos": 8,
                })
        porcentaje.assert_called_once_with(interval=0.2)

    def test_memoria(self):
        memoria = SimpleNamespace(total=1000, available=600, percent=40.0)
        with patch("app.monitor.psutil.virtual_memory", return_value=memoria):
            self.assertEqual(monitor.obtener_memoria(), {
                "total_bytes": 1000, "usada_bytes": 400,
                "disponible_bytes": 600, "porcentaje": 40.0,
            })

    def test_disco(self):
        disco = SimpleNamespace(total=1000, used=500, free=450, percent=52.6)
        with patch("app.monitor.psutil.disk_usage", return_value=disco) as uso:
            self.assertEqual(monitor.obtener_disco("/"), {
                "ruta": "/", "total_bytes": 1000, "usado_bytes": 500,
                "libre_bytes": 450, "porcentaje": 52.6,
            })
        uso.assert_called_once_with("/")

    def test_sistema(self):
        with patch("app.monitor.time.time", return_value=1500):
            with patch("app.monitor.psutil.boot_time", return_value=1000):
                self.assertEqual(monitor.obtener_sistema()["tiempo_activo_segundos"], 500)

    def test_distribucion_no_disponible(self):
        with patch("app.monitor.platform.freedesktop_os_release", side_effect=OSError):
            self.assertEqual(monitor.obtener_sistema()["distribucion"], monitor.platform.system())

    def test_metricas_reales(self):
        datos = monitor.obtener_metricas()
        self.assertEqual(set(datos), {"cpu", "memoria", "disco", "sistema"})
        for recurso in ("cpu", "memoria", "disco"):
            self.assertGreaterEqual(datos[recurso]["porcentaje"], 0)
            self.assertLessEqual(datos[recurso]["porcentaje"], 100)
        self.assertGreater(datos["memoria"]["total_bytes"], 0)
        self.assertGreater(datos["disco"]["total_bytes"], 0)
        self.assertGreaterEqual(datos["sistema"]["tiempo_activo_segundos"], 0)
        self.assertEqual(json.loads(json.dumps(datos)), datos)
