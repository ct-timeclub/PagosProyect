import cargarDatos as cargar
from flask import Flask, render_template, redirect, url_for, request, jsonify
from flask_dance.contrib.google import make_google_blueprint, google
import os

app = Flask("app.py")
app.secret_key = os.getenv("FLASK_SECRET_KEY", "clave-secreta")

os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1' #para pruebas, quitar al mandar a producción.

google_bp = make_google_blueprint(
    client_id="XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX",
    client_secret="XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX",
    scope=[
        "openid",
        "https://www.googleapis.com/auth/userinfo.email",
        "https://www.googleapis.com/auth/userinfo.profile"
    ]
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
    ALLOWED_USERS = {"roberto.carlos.lopez.arteaga25@gmail.com", "coordinacion.tecnica.tc@gmail.com"} #Agregar usuarios: Milo, Lidia, Carlos, CT
    if email not in ALLOWED_USERS:
        return "No tienes acceso", 403
    
    data, columns = cargar.cargarDatos.cargar()
    for row in data:
        try:
            row[4] = int(float(row[4]))
        except:
            row[4] = 0
        
    return render_template("index.html", data = data, columns = columns)

@app.route('/agregar-pago', methods=['POST'])
def agregar_pago():
    
    data = request.get_json()
    try:
        alumno = data.get('alumno', '')
        grupo = data.get('grupo', '')
        mensualidad = data.get('mensualidad', '')
        mes = data.get('mes', '')
        monto = data.get('monto', '')
        fecha = data.get('fecha', '')
        notas = data.get('notas', '')

        if not alumno or not grupo or not mensualidad or not mes or not monto or not fecha:
            return jsonify({"success": False, "message": "Faltan datos obligatorios"}), 400

        # Obtén la hoja para escribir
        sheet = cargar.cargarDatos.obtener_sheet()

        # Prepara la fila (ajusta orden si tu hoja es diferente)
        nueva_fila = [alumno, grupo, mensualidad, mes, monto, fecha, notas]

        # Agrega la fila en Google Sheets
        sheet.append_row(nueva_fila)

        return jsonify({"success": True})

    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500
    

if __name__ == "__main__":
    app.run(debug=True)