import sqlite3
from flask import Flask, render_template, request

# Creamos la aplicación dentro del servidor
app = Flask(__name__)

def inicializar_db():
    conexion = sqlite3.connect('reservas.db')
    cursor = conexion.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reservas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        email TEXT NOT NULL,
        telefono TEXT NOT NULL,
        consulta TEXT NOT NULL,
        modalidad TEXT NOT NULL,
        fecha TEXT NOT NULL,
        hora TEXT NOT NULL,
        mensaje TEXT,
        fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
    conexion.commit()
    conexion.close()

inicializar_db()

# 1. Página de inicio
@app.route('/')
@app.route('/index')
def inicio():
    return render_template('index.html')

# 2. Sobre mí
@app.route('/sobre-mi')
def sobre_mi():
    return render_template('sobre-mi.html')

# 3. Reservas (formulario y guardado en base de datos)
@app.route('/reservas', methods=['GET', 'POST'])
def reservas():
    mensaje_confirmacion = None

    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        telefono = request.form['telefono']
        consulta = request.form['consulta']
        modalidad = request.form['modalidad']
        fecha = request.form['fecha']
        hora = request.form['hora']
        mensaje = request.form.get('mensaje', '')

        # Guardar en la base de datos (dentro del if con 8 espacios)
        conexion = sqlite3.connect('reservas.db')
        cursor = conexion.cursor()
        cursor.execute('''
            INSERT INTO reservas (nombre, email, telefono, consulta, modalidad, fecha, hora, mensaje)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (nombre, email, telefono, consulta, modalidad, fecha, hora, mensaje))
        conexion.commit()
        conexion.close()

        mensaje_confirmacion = f"¡Gracias {nombre}! Tu cita ha sido reservada con éxito."

    return render_template('reservas.html', confirmacion=mensaje_confirmacion)

# 4. Eventos y talleres
@app.route('/eventos')
def eventos():
    return render_template('eventos.html')

# 5. Tipos de consulta
@app.route('/consultas')
def consultas():
    return render_template('consultas.html')

# 6. Bonos y precios
@app.route('/precios')
def precios():
    return render_template('precios.html')

# 7. Contacto
@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

# Arrancar el servidor en modo desarrollo
if __name__ == '__main__':
    app.run(debug=True)