from flask import Flask, redirect, url_for, request, render_template
app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/inicio")
def inicio():
    return render_template("index.html")

@app.route("/herramienta")
def herramienta():
    return render_template("herramientas.html")

@app.route("/proyectos")
def proyectos():
    return render_template("proyecto.html")

@app.route("/trayectoria")
def trayectoria():
    return render_template("sobremi.html")

@app.route("/contacto")
def contacto():
    return render_template("contacto.html")

if __name__ == "__main__":
    app.run(debug=True)