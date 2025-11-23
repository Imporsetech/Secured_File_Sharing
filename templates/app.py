from flask import Flask, request, render_template, send_file
import os
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

app = Flask(__name__)

# Folder to store uploaded files
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# AES key (16 bytes for AES-128)
key = get_random_bytes(16)

# ----- Encryption Function -----
def encrypt_file(file_path, key):
    with open(file_path, 'rb') as f:
        data = f.read()
    cipher = AES.new(key, AES.MODE_CBC)
    ct_bytes = cipher.encrypt(pad(data, AES.block_size))
    # Save IV + ciphertext
    with open(file_path + ".enc", 'wb') as f:
        f.write(cipher.iv + ct_bytes)
    os.remove(file_path)  # Remove plaintext file

# ----- Decryption Function -----
def decrypt_file(file_path, key):
    with open(file_path, 'rb') as f:
        iv = f.read(16)
        ct = f.read()
    cipher = AES.new(key, AES.MODE_CBC, iv)
    data = unpad(cipher.decrypt(ct), AES.block_size)
    dec_path = file_path.replace('.enc', '')
    with open(dec_path, 'wb') as f:
        f.write(data)
    return dec_path

# ----- Home Page -----
@app.route('/')
def index():
    # List available encrypted files
    files = [f.replace('.enc','') for f in os.listdir(UPLOAD_FOLDER) if f.endswith('.enc')]
    return render_template('index.html', files=files)

# ----- Upload File -----
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "No file part"
    file = request.files['file']
    if file.filename == '':
        return "No selected file"
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)
    
    # Encrypt the file
    encrypt_file(filepath, key)
    
    return f"File '{file.filename}' uploaded and encrypted successfully!"

# ----- Download File -----
@app.route('/download/<filename>')
def download_file(filename):
    enc_path = os.path.join(app.config['UPLOAD_FOLDER'], filename + ".enc")
    if not os.path.exists(enc_path):
        return "File not found!"
    
    dec_file_path = decrypt_file(enc_path, key)
    return send_file(dec_file_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
