"""Pruebas de los endpoints JSON de SysMonitor."""

import unittest
from unittest.mock import patch

import psutil

from app.app import app


class TestAPI(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def comprobar_json(self, ruta, funcion, datos):
        with patch("app.app." + funcion, return_value=datos) as obtener:
            respuesta = self.client.get(ruta)
        obtener.assert_called_once_with()
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.mimetype, "application/json")
        self.assertEqual(respuesta.get_json(), datos)
        self.assertEqual(respuesta.headers["Cache-Control"], "no-store")

    def test_metricas(self):
        datos = {"cpu": {"porcentaje": 25.5}, "memoria": {"porcentaje": 60},
                 "disco": {"porcentaje": 45}, "sistema": {"sistema": "Linux"}}
        self.comprobar_json("/api/metricas", "obtener_metricas", datos)

    def test_cpu(self):
        self.comprobar_json("/api/cpu", "obtener_cpu",
                            {"porcentaje": 25, "nucleos_fisicos": None})

    def test_memoria(self):
        self.comprobar_json("/api/memoria", "obtener_memoria", {"porcentaje": 60})

    def test_disco(self):
        self.comprobar_json("/api/disco", "obtener_disco", {"ruta": "/", "porcentaje": 45})

    def test_sistema(self):
        self.comprobar_json("/api/sistema", "obtener_sistema", {"sistema": "Linux"})

    def test_metricas_reales(self):
        respuesta = self.client.get("/api/metricas")
        self.assertEqual(respuesta.status_code, 200)
        datos = respuesta.get_json()
        self.assertEqual(set(datos), {"cpu", "memoria", "disco", "sistema"})
        for recurso in ("cpu", "memoria", "disco"):
            self.assertTrue(0 <= datos[recurso]["porcentaje"] <= 100)

    def test_metodos_y_ruta_inexistente(self):
        self.assertEqual(self.client.post("/api/metricas").status_code, 405)
        self.assertEqual(self.client.get("/api/no-existe").status_code, 404)

    def test_error_de_monitorizacion(self):
        for error in (OSError("detalle interno"), psutil.AccessDenied()):
            with self.subTest(error=type(error).__name__):
                with patch("app.app.obtener_cpu", side_effect=error):
                    with self.assertLogs(app.logger, level="ERROR"):
                        respuesta = self.client.get("/api/cpu")
                self.assertEqual(respuesta.status_code, 503)
                self.assertEqual(respuesta.get_json(), {"error": "No se pudieron obtener las métricas"})
                self.assertEqual(respuesta.headers["Cache-Control"], "no-store")

    def test_metricas_actualizadas(self):
        with patch("app.app.obtener_cpu", side_effect=[{"porcentaje": 10}, {"porcentaje": 80}]) as obtener:
            primera = self.client.get("/api/cpu")
            segunda = self.client.get("/api/cpu")
        self.assertEqual(primera.get_json()["porcentaje"], 10)
        self.assertEqual(segunda.get_json()["porcentaje"], 80)
        self.assertEqual(obtener.call_count, 2)
