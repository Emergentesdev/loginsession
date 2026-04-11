from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "1a8b9d05764c22a4e399a8056b8a08c45"  

@app.route("/")
def index():
    if "usuario" in session:
        return redirect(url_for("inicio"))
    return render_template("login.html")

@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        usuario = request.form["usuario"]
        password = request.form["password"]
        color = request.form["color"]

        # Crear lista de usuarios en sesión si no existe
        if "usuarios" not in session:
            session["usuarios"] = {}

        usuarios = session["usuarios"]
        usuarios[usuario] = {"password": password, "color": color}
        session["usuarios"] = usuarios

        return redirect(url_for("index"))

    return render_template("registro.html")

@app.route("/login", methods=["POST"])
def login():
    usuario = request.form["usuario"]
    password = request.form["password"]

    # Caso especial admin
    if usuario == "admin" and password == "12345678":
        session["usuario"] = usuario
        session["color"] = "#87CEEB"  # azul cielo
        return redirect(url_for("inicio"))

    # Verificar en lista de usuarios registrados
    usuarios = session.get("usuarios", {})
    if usuario in usuarios and usuarios[usuario]["password"] == password:
        session["usuario"] = usuario
        session["color"] = usuarios[usuario]["color"]
        return redirect(url_for("inicio"))

    return render_template("login.html", error="Usuario o contraseña incorrectos")

@app.route("/inicio")
def inicio():
    if "usuario" in session:
        usuario = session["usuario"]
        color = session.get("color", "#ffffff")
        return render_template("inicio.html", usuario=usuario, color=color)
    return redirect(url_for("index"))

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
