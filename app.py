from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)
DB = "profesores.db"

def get_connection():
    return sqlite3.connect(DB)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/profesores")
def ver_profesores():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Profesor")
    profesores = cursor.fetchall()
    conn.close()
    return render_template("ver_profesores.html", profesores=profesores)

@app.route("/agregar_profesor", methods=["POST"])
def agregar_profesor():
    datos = (
        request.form["nombre"],
        request.form["apellido"],
        request.form["celular"],
        request.form["localidad"],
        request.form["email"]
    )
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Profesor (nombre, apellido, celular, localidad, email) VALUES (?, ?, ?, ?, ?)", datos)
    conn.commit()
    conn.close()
    return redirect("/profesores")



@app.route("/agregar_materia", methods=["POST"])
def agregar_materia():
    nombre = request.form["nombre"]
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Materia (nombre) VALUES (?)", (nombre,))
    conn.commit()
    conn.close()
    return redirect("/materias")

@app.route("/asociar", methods=["GET", "POST"])
def asociar():
    conn = get_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        id_prof = request.form["profesor"]
        id_mat = request.form["materia"]
        cursor.execute("SELECT * FROM Profesor_Materia WHERE id_profesor = ? AND id_materia = ?", (id_prof, id_mat))
        if cursor.fetchone() is None:
            cursor.execute("INSERT INTO Profesor_Materia (id_profesor, id_materia) VALUES (?, ?)", (id_prof, id_mat))
            conn.commit()
        conn.close()
        return redirect("/asociar")

    cursor.execute("SELECT id_profesor, nombre || ' ' || apellido FROM Profesor")
    profesores = cursor.fetchall()
    cursor.execute("SELECT id_materia, nombre FROM Materia")
    materias = cursor.fetchall()
    conn.close()
    return render_template("asociar.html", profesores=profesores, materias=materias)

if __name__ == "__main__":
    app.run(debug=True)


cccc