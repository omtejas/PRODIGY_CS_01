import threading
import webview
import sys
import time
import socket
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def caesar_cipher(text, shift, mode):
    result = ""
    if mode == 'decrypt':
        shift = -shift
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/cipher', methods=['POST'])
def cipher():
    data = request.get_json()
    text = data.get('text', '')
    shift = int(data.get('shift', 0))
    mode = data.get('mode', 'encrypt')
    result = caesar_cipher(text, shift, mode)
    return jsonify({'status': 'success', 'result': result})

def find_free_port():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(('127.0.0.1', 0))
    port = s.getsockname()[1]
    s.close()
    return port

if __name__ == '__main__':
    print("--- CYBERSECURITY TASK 1: CAESAR CIPHER ---")
    
    port = 5000
    try:
        port = find_free_port()
    except Exception as e:
        print(f"[*] Warning: Could not dynamically bind port, defaulting to 5000. Error: {e}")
        
    def run_flask():
        try:
            app.run(host='127.0.0.1', port=port, debug=False, use_reloader=False)
        except Exception as ex:
            print(f"[!] Critical: Flask server failed to initialize: {ex}")
            sys.exit(1)

    flask_thread = threading.Thread(target=run_flask)
    flask_thread.daemon = True
    flask_thread.start()
    
    # Allow some time for Flask to spin up
    time.sleep(0.5)

    try:
        webview.create_window(
            title='Prodigy InfoTech - Caesar Cipher Cryptographic Node',
            url=f'http://127.0.0.1:{port}',
            width=1000,
            height=700,
            resizable=True,
            min_size=(800, 600)
        )
        webview.start()
    except Exception as e:
        print(f"[!] Failed to initialize PyWebView Window environment: {e}")
        print(f"[*] Fallback: You can view the application in your browser at: http://127.0.0.1:{port}")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n[*] Exiting server...")