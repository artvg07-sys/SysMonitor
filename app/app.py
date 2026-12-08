"""Servidor web de desarrollo de SysMonitor."""

import psutil
from flask import Flask, jsonify, render_template

from app.monitor import (
    obtener_cpu, obtener_disco, obtener_memoria, obtener_metricas, obtener_sistema,
)

app = Flask(__name__)


@app.route("/")
def inicio():
    metricas = obtener_metricas()
    return render_template("index.html", metricas=metricas)


@app.route("/health")
def salud():
    return "OK\n", 200, {"Content-Type": "text/plain; charset=utf-8"}


def respuesta_metricas(obtener):
    try:
        respuesta = jsonify(obtener())
    except (OSError, psutil.Error):
        app.logger.exception("No se pudieron obtener las métricas")
        respuesta = jsonify({"error": "No se pudieron obtener las métricas"})
        respuesta.status_code = 503
    respuesta.headers["Cache-Control"] = "no-store"
    return respuesta


@app.route("/api/metricas")
def api_metricas():
    return respuesta_metricas(obtener_metricas)


@app.route("/api/cpu")
def api_cpu():
    return respuesta_metricas(obtener_cpu)


@app.route("/api/memoria")
def api_memoria():
    return respuesta_metricas(obtener_memoria)


@app.route("/api/disco")
def api_disco():
    return respuesta_metricas(obtener_disco)


@app.route("/api/sistema")
def api_sistema():
    return respuesta_metricas(obtener_sistema)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
