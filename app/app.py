from flask import Flask, render_template, request

app = Flask(__name__, template_folder="templates", static_folder="static")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    nota1 = nota2 = nota3 = asistencia = ""
    promedio = resultado = None

    if request.method == "POST":
        nota1 = request.form["nota1"]
        nota2 = request.form["nota2"]
        nota3 = request.form["nota3"]
        asistencia = request.form["asistencia"]

        try:
            n1 = int(nota1)
            n2 = int(nota2)
            n3 = int(nota3)
            a = int(asistencia)

            if not (10 <= n1 <= 70 and 10 <= n2 <= 70 and 10 <= n3 <= 70 and 0 <= a <= 100):
                resultado = "Valores fuera de rango"
            else:
                promedio = (n1 + n2 + n3) / 3
                resultado = "Aprobado" if promedio >= 40 and a >= 75 else "Reprobado"
        except ValueError:
            resultado = "Error en los datos ingresados"

    return render_template("ejercicio1.html",
                            nota1=nota1, nota2=nota2, nota3=nota3,
                            asistencia=asistencia,
                            promedio=promedio, resultado=resultado)

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    nombre1 = nombre2 = nombre3 = ""
    nombre_largo = ""
    cantidad = 0

    if request.method == "POST":
        nombre1 = request.form["nombre1"].strip()
        nombre2 = request.form["nombre2"].strip()
        nombre3 = request.form["nombre3"].strip()

        nombres = [nombre1, nombre2, nombre3]

        if "" in nombres:
            nombre_largo = "Faltan nombres"
            cantidad = 0
        else:
            nombre_largo = max(nombres, key=len)
            cantidad = len(nombre_largo)

    return render_template("ejercicio2.html",
                            nombre1=nombre1, nombre2=nombre2, nombre3=nombre3,
                            nombre=nombre_largo, cantidad=cantidad)
