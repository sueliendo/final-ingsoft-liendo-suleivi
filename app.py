from flask import Flask

app = Flask(__name__)

@app.route("/")
def alumno():
    nombre = "Suleivi"
    apellido = "Liendo"
    dni = "12345678"

    return f"""
    <html>
        <body>
            <h1>Datos del Alumno</h1>
            <p><strong>Nombre:</strong> {nombre}</p>
            <p><strong>Apellido:</strong> {apellido}</p>
            <p><strong>DNI:</strong> {dni}</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)

