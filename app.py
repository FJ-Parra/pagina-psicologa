from flask import Flask, render_template

# Creamos la aplicación dentro del servidor
app = Flask(__name__)

# 1. Página de inicio
@app.route('/')
@app.route('/index')
def inicio():
    return render_template('index.html')

# 2. Sobre mí
@app.route('/sobre-mi')
def sobre_mi():
    return render_template('sobre-mi.html')

# 3. Reservas (formulario)
@app.route('/reservas')
def reservas():
    return render_template('reservas.html')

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