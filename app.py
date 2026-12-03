from flask import Flask, request, make_response
from markupsafe import escape

app = Flask(__name__)

@app.route('/')
def index():
    # MITIGACIÓN XSS: Se escapa la entrada del usuario para evitar ejecución de scripts maliciosos
    user_input = escape(request.args.get('input', ''))
    response = make_response(f'<h1>{user_input}</h1>')
    
    # Cabeceras de seguridad HTTP (Mitigación de hallazgos OWASP ZAP)
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    return response

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=False)