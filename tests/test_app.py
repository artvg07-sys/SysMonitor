"""Pruebas HTTP del servidor Flask sin abrir un puerto real."""

import unittest
from unittest.mock import patch

from app.app import app


METRICAS = {
    "cpu": {"porcentaje": 25.5, "nucleos_fisicos": 4, "nucleos_logicos": 8},
    "memoria": {"porcentaje": 60.0, "disponible_bytes": 2147483648},
    "disco": {"ruta": "/", "porcentaje": 45.0},
    "sistema": {"distribucion": "Linux de prueba", "kernel": "6.0",
                "arquitectura": "x86_64", "tiempo_activo_segundos": 120},
}


class TestApp(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_inicio(self):
        with patch("app.app.obtener_metricas", return_value=METRICAS) as obtener:
            respuesta = self.client.get("/")
        obtener.assert_called_once_with()
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.mimetype, "text/html")
        html = respuesta.get_data(as_text=True)
        for texto in ("SysMonitor", "25.5 %", "60.0 %", "45.0 %",
                      "Linux de prueba", "2.0 GiB"):
            self.assertIn(texto, html)

    def test_salud(self):
        with patch("app.app.obtener_metricas") as obtener:
            respuesta = self.client.get("/health")
        obtener.assert_not_called()
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.mimetype, "text/plain")
        self.assertEqual(respuesta.get_data(as_text=True), "OK\n")

    def test_ruta_inexistente(self):
        self.assertEqual(self.client.get("/no-existe").status_code, 404)

    def test_metodo_no_permitido(self):
        self.assertEqual(self.client.post("/").status_code, 405)

    def test_inicio_con_metricas_reales(self):
        respuesta = self.client.get("/")
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("SysMonitor", respuesta.get_data(as_text=True))
