import cargarDatos as cargar
from flask import Flask, render_template, redirect, url_for
from flask_dance.contrib.google import make_google_blueprint, google
import os

app = Flask("app.py")
app.secret_key = os.getenv("FLASK_SECRET_KEY", "clave-secreta")

# Crea la conexión con Google
google_bp = make_google_blueprint(
    client_id="XXXXXXXXXXXXXXXXXXXXXX",
    client_secret="XXXXXXXXXXXXXXXXX",
    scope=["profile", "email"],
    redirect_url="/"
)
# Registra el blueprint de autenticación
app.register_blueprint(google_bp, url_prefix="/login")

@app.route("/")
def index():
    
    if not google.authorized:
        return redirect(url_for("google.login"))

    resp = google.get("/oauth2/v2/userinfo")
    if not resp.ok:
        return "Error al obtener datos de Google", 500

    user_info = resp.json()
    email = user_info["email"]

    # Verificación básica (ajústala según lo que necesites)
    if not email.endswith("@gmail.com"):
        return "No tienes acceso", 403
    
    data, columns = cargar.cargarDatos.cargar()
    for row in data:
        try:
            row[4] = int(float(row[4]))
        except:
            row[4] = 0
        
    return render_template("index.html", data = data, columns = columns)

if __name__ == "__main__":
    app.run(debug=True)