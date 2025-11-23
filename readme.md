# Secure File Sharing System

A simple and secure file sharing system built with **Python Flask** and **AES encryption**.  
This system allows users to upload files securely, encrypts them automatically, and provides a safe way to download and decrypt files.  

---

## Features

- Secure file upload with AES encryption (AES-128 CBC mode)  
- Automatic decryption for downloads  
- Simple web interface for file management  
- Encryption keys handled securely in memory (for demo purposes)  
- Project ready for learning and demonstration of secure file handling  

---

## Tech Stack

- **Backend:** Python 3, Flask  
- **Encryption:** PyCryptodome (AES)  
- **Frontend:** HTML  
- **Version Control:** Git & GitHub  

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/<YourUsername>/SecureFileSharing.git
cd SecureFileSharing

    Create and activate a virtual environment:

python -m venv venv
venv\Scripts\activate

    Install dependencies:

pip install -r requirements.txt

    If you don’t have a requirements.txt, install manually:

pip install flask pycryptodome

Usage

    Run the Flask application:

python app.py

    Open your browser and go to:

http://127.0.0.1:5000/

    Upload files via the form — they will be encrypted automatically.

    Download files from the list — they will be decrypted on download.

Project Structure

SecureFileSharing/
│
├── app.py              # Main Flask application
├── templates/
│    └── index.html     # HTML interface for file upload/download
├── uploads/            # Folder for encrypted files (ignored in Git)
├── static/             # Optional: CSS/JS
├── README.md           # Project documentation
└── .gitignore          # Ignore unnecessary files (venv, uploads)

Security Overview

    AES Encryption: All uploaded files are encrypted using AES-128 in CBC mode.

    Key Management: The encryption key is generated on app start. For production, keys should be securely stored using environment variables or key vaults.

    Encrypted Storage: Files stored on disk are always encrypted (.enc extension).

    Decryption: Only occurs temporarily during download; plaintext is not stored permanently.

Notes

    This project is intended for educational purposes and internship demonstration.

    For production use, implement proper authentication, secure key storage, and HTTPS.
