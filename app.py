import cargarDatos as cargar
from flask import Flask, render_template

app = Flask("app.py")

@app.route("/")
def index():
    data, columns = cargar.cargarDatos.cargar()
    for row in data:
        try:
            row[4] = int(float(row[4]))
        except:
            row[4] = 0
        
    return render_template("index.html", data = data, columns = columns)

if __name__ == "__main__":
    app.run(debug=True)