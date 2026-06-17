import os
from flask import Flask, request, redirect, url_for, session, send_file
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'clave_tecnica_2026'

# --- CONFIGURACIÓN DE CARPETA ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'hojas_de_vida')

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# --- 1. LOGIN DIRECTO ---
@app.route('/')
def login():
    if 'user' in session:
        return redirect(url_for('subir_cv'))
        
    return '''
        <div style="text-align:center; margin-top:100px; font-family:Arial;">
            <h2 style="color:#2c3e50;">Acceso al Sistema</h2>
            <form action="/auth" method="post" style="display:inline-block; border:1px solid #ccc; padding:30px; border-radius:10px;">
                <input type="email" name="user" placeholder="Correo electrónico" required style="margin-bottom:10px; padding:10px; width:250px;"><br>
                <input type="password" name="pass" placeholder="Contraseña (1234)" required style="margin-bottom:15px; padding:10px; width:250px;"><br>
                <button type="submit" style="background:#27ae60; color:white; border:none; padding:12px 25px; cursor:pointer; border-radius:5px; width:100%; font-weight:bold;">ENTRAR</button>
            </form>
        </div>
    '''

# --- 2. VALIDACIÓN ---
@app.route('/auth', methods=['POST'])
def auth():
    # El código dentro de la función DEBE tener este espacio a la izquierda
    if request.form.get('pass') == '1234':
        session['user'] = request.form.get('user')
        return redirect(url_for('subir_cv'))
    return "<h3>Clave incorrecta. <a href='/'>Volver</a></h3>"

# --- 3. FORMULARIO DE SUBIDA ---
@app.route('/enviar-cv')
def subir_cv():
    if 'user' not in session:
        return redirect(url_for('login'))
        
    return f'''
        <div style="text-align:center; margin-top:80px; font-family:Arial;">
            <h3>Sesión iniciada: {session['user']}</h3>
            <div style="border:2px dashed #3498db; display:inline-block; padding:40px; border-radius:15px; background:#f4f9ff;">
                <h2 style="color:#2980b9;">Seleccione su Hoja de Vida (PDF)</h2>
                <form action="/procesar" method="post" enctype="multipart/form-data">
                    <input type="file" name="archivo_cv" accept=".pdf" required style="margin-bottom:20px;"><br>
                    <button type="submit" style="background:#3498db; color:white; border:none; padding:12px 25px; cursor:pointer; border-radius:5px; font-weight:bold;">SUBIR AHORA</button>
                </form>
            </div>
            <br><br><a href="/salir" style="color:red; text-decoration:none;">Cerrar sesión</a>
        </div>
    '''

# --- 4. PROCESAR ARCHIVO ---
@app.route('/procesar', methods=['POST'])
def procesar():
    if 'user' not in session:
        return redirect(url_for('login'))

    file = request.files.get('archivo_cv')
    if file and file.filename.endswith('.pdf'):
        filename = secure_filename(file.filename)
        usuario = session['user'].replace("@", "_").replace(".", "_")
        nombre_final = f"CV_{usuario}_{filename}"
        
        file.save(os.path.join(UPLOAD_FOLDER, nombre_final))
        
        return f'''
            <div style="text-align:center; margin-top:100px; font-family:Arial;">
                <h2 style="color:#27ae60;">¡Archivo Recibido!</h2>
                <p>Se ha guardado en la carpeta del servidor.</p>
                <a href="/enviar-cv">Subir otro</a> | <a href="/salir">Salir</a>
            </div>
        '''
    return "Error: Solo PDF."

# --- 5. SALIR ---
@app.route('/salir')
def salir():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)