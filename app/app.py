"""Servidor web de desarrollo de SysMonitor."""

from flask import Flask, render_template

from app.monitor import obtener_metricas

app = Flask(__name__)


@app.route("/")
def inicio():
    metricas = obtener_metricas()
    return render_template("index.html", metricas=metricas)


@app.route("/health")
def salud():
    return "OK\n", 200, {"Content-Type": "text/plain; charset=utf-8"}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
