from flask import Flask, render_template

app = Flask(__name__)           # Crear una instancia de la aplicación Flask

@app.route('/')                 # Ruta para la página principal, y asi con todas las demas
def index():
    return render_template(     # Renderiza la plantilla HTML
        'index.html',
        breadcrumb=["Inicio"]   # Breadcrumb para la página principal y asi con todas las demas
    )

@app.route('/sistema-ambiental')
def sistema():
    return render_template(
        'sistema.html',
        breadcrumb=["Inicio", "Sistema de Gestión Ambiental"]
    )

@app.route('/futuro')
def futuro():
    return render_template(
        'futuro.html',
        breadcrumb=["Inicio", "Futuro del Planeta"]
    )

@app.route('/tres-r')
def tres_r():
    return render_template(
        'tres_r.html',
        breadcrumb=["Inicio", "Las 3 R"]
    )

if __name__ == '__main__':
    app.run(debug=True)