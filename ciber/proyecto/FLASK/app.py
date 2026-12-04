import base64
from flask import Flask, render_template, request, jsonify
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature

app = Flask(__name__)

# Generación automática del par de llaves RSA en memoria al iniciar la aplicación
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)
public_key = private_key.public_key()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sign', methods=['POST'])
def sign_file():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No se encontró ningún archivo'}), 400
        
        file = request.files['file']
        file_bytes = file.read()
        
        if len(file_bytes) == 0:
            return jsonify({'error': 'El archivo seleccionado está vacío'}), 400
        
        # Leer el contenido legible si es texto plano
        try:
            original_text = file_bytes.decode('utf-8')
        except UnicodeDecodeError:
            original_text = "[Archivo binario / PDF - No legible directamente como texto]"

        # Firmar el documento usando la llave privada
        signature = private_key.sign(
            file_bytes,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        signature_b64 = base64.b64encode(signature).decode('utf-8')
        
        return jsonify({
            'success': True,
            'original_text': original_text,
            'signature': signature_b64
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/verify', methods=['POST'])
def verify_file():
    try:
        if 'file' not in request.files or 'signature' not in request.form:
            return jsonify({'error': 'Falta el archivo o la firma'}), 400
        
        file = request.files['file']
        file_bytes = file.read()
        signature_b64 = request.form['signature']
        
        if len(file_bytes) == 0:
            return jsonify({'error': 'El archivo seleccionado está vacío'}), 400
        
        try:
            original_text = file_bytes.decode('utf-8')
        except UnicodeDecodeError:
            original_text = "[Archivo binario / PDF - No legible directamente como texto]"

        signature_bytes = base64.b64decode(signature_b64)
        
        # Verificar la firma usando la llave pública
        public_key.verify(
            signature_bytes,
            file_bytes,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return jsonify({
            'success': True,
            'tampered': False,
            'original_text': original_text,
            'message': '¡Firma VÁLIDA! El documento NO ha sido modificado ni alterado.'
        })
    except InvalidSignature:
        return jsonify({
            'success': True,
            'tampered': True,
            'original_text': original_text,
            'message': '¡ALERTA! El documento ha sido modificado, violado o alterado.'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)