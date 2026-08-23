from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

DATABASE = "database.db"



# CONEXIÓN A LA BASE DE DATOS

def conectar_db():
    conexion = sqlite3.connect(DATABASE)
    conexion.row_factory = sqlite3.Row
    return conexion


# CREAR TABLA DE PRODUCTOS

def crear_tabla():
    conexion = conectar_db()

    conexion.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            precio REAL NOT NULL,
            cantidad INTEGER NOT NULL
        )
    """)

    conexion.commit()
    conexion.close()

# PÁGINA PRINCIPAL

@app.route("/")
def inicio():

    conexion = conectar_db()

    productos = conexion.execute("""
        SELECT * FROM productos
    """).fetchall()

    conexion.close()

    return render_template(
        "index.html",
        productos=productos
    )


# REGISTRAR PRODUCTO

@app.route("/registrar", methods=["GET", "POST"])
def registrar():

    if request.method == "POST":

        nombre = request.form["nombre"]
        categoria = request.form["categoria"]
        precio = request.form["precio"]
        cantidad = request.form["cantidad"]

        conexion = conectar_db()

        conexion.execute("""
            INSERT INTO productos
            (nombre, categoria, precio, cantidad)
            VALUES (?, ?, ?, ?)
        """, (
            nombre,
            categoria,
            precio,
            cantidad
        ))

        conexion.commit()
        conexion.close()

        return redirect("/")

    return render_template("agregar.html")


# BUSCAR PRODUCTO

@app.route("/buscar")
def buscar():

    termino = request.args.get("termino", "")

    conexion = conectar_db()

    productos = conexion.execute("""
        SELECT * FROM productos
        WHERE nombre LIKE ?
    """, (
        f"%{termino}%",
    )).fetchall()

    conexion.close()

    return render_template(
        "index.html",
        productos=productos
    )


# EDITAR PRODUCTO

@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):

    conexion = conectar_db()

    # Buscar producto por ID
    producto = conexion.execute("""
        SELECT * FROM productos
        WHERE id = ?
    """, (
        id,
    )).fetchone()

    # Si no existe
    if producto is None:

        conexion.close()

        return "Producto no encontrado", 404

    # Si se envió el formulario
    if request.method == "POST":

        nombre = request.form["nombre"]
        categoria = request.form["categoria"]
        precio = request.form["precio"]
        cantidad = request.form["cantidad"]

        conexion.execute("""
            UPDATE productos
            SET nombre = ?,
                categoria = ?,
                precio = ?,
                cantidad = ?
            WHERE id = ?
        """, (
            nombre,
            categoria,
            precio,
            cantidad,
            id
        ))

        conexion.commit()
        conexion.close()

        return redirect("/")

    conexion.close()

    return render_template(
        "editar.html",
        producto=producto
    )


# INICIAR APLICACIÓN

if __name__ == "__main__":

    crear_tabla()

    app.run(debug=True)