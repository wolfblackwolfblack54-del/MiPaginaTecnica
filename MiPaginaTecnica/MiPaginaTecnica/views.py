from flask import Flask, render_template_string

# DISEÑO PROFESIONAL CON LOGO INYECTADO
PAGINA_ZARED = '''
<!DOCTYPE html>
<html>
<head>
    <style>
        body { background: linear-gradient(135deg, #1a2a6c, #2a5298); font-family: 'Segoe UI', sans-serif; margin: 0; display: flex; justify-content: center; align-items: center; height: 100vh; }
        .card { background: white; padding: 40px; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.3); text-align: center; width: 320px; }
        .logo { width: 140px; margin-bottom: 20px; }
        h2 { color: #333; margin-bottom: 25px; }
        input { width: 100%; padding: 12px; margin-bottom: 15px; border: 1px solid #ddd; border-radius: 8px; box-sizing: border-box; }
        button { width: 100%; padding: 12px; background: #1a2a6c; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: bold; }
    </style>
</head>
<body>
    <div class="card">
        <img src="https://i.postimg.cc/85m4mS7L/zared-logo.png" class="logo">
        <h2>Portal ZARED</h2>
        <input type="text" placeholder="Usuario">
        <input type="password" placeholder="Contraseña">
        <button type="button">INGRESAR</button>
    </div>
</body>
</html>
'''

# Reemplaza tu ruta principal por esta
@app.route('/')
def home():
    return render_template_string(PAGINA_ZARED)