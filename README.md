# AetherShift: Caesar Cipher Cryptographic Node

An interactive, local-first hybrid desktop application representing **Task 1: Caesar Cipher Encryption/Decryption** for the **Prodigy InfoTech Cybersecurity Internship**.

AetherShift combines a lightweight Python **Flask** backend with a futuristic, web-hybrid GUI rendered using **pywebview** and styled with an immersive, glassmorphic "Cyber-Glass" void terminal.

---

## 🔐 Cryptographic Theory: The Caesar Cipher

The Caesar Cipher is one of the earliest and simplest classical substitution ciphers. Named after Julius Caesar, who utilized it to secure military correspondence, it operates by shifting each letter in the plaintext by a fixed number of positions down the alphabet.

### Mathematical Formulation

Given a shift parameter (key) $s$ where $0 \le s < 26$, the encryption of a character $x$ is defined as:

$$E_s(x) = (x + s) \pmod{26}$$

The decryption of a cipher character $c$ with the same key $s$ is:

$$D_s(x) = (c - s) \pmod{26}$$

### Cipher Characteristics & Limitations
- **Symmetric Cipher**: Uses the same key for encryption and decryption.
- **Substitution Type**: Monoalphabetic (each plaintext letter always maps to the same ciphertext letter for a given shift).
- **Vulnerabilities**: Extremely susceptible to **Frequency Analysis** and **Brute-force attacks**, as there are only 25 possible active shift combinations.

AetherShift handles modern edge cases:
- Case preservation (uppercase and lowercase are shifted within their respective bounds).
- Non-alphabetic character preservation (spaces, numbers, symbols, and punctuation remain untouched).
- Dynamic wrap-around (handles shifts larger than 26 via modulo operations).

---

## 🛠️ Installation Steps

Ensure you have Python 3.8+ installed on your system.

1. **Navigate to the Project Directory**:
   ```bash
   cd PRODIGY_CS_01
   ```

2. **Create a Local Virtual Environment**:
   * **Linux/macOS**:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
   * **Windows**:
     ```cmd
     python -m venv venv
     venv\Scripts\activate
     ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Execution Instructions

To launch the hybrid desktop interface:
```bash
python app.py
```

*Note: The application dynamically scans for a free port on your loopback interface (localhost) to start the Flask daemon, and then spawns a Chromium-based standalone GUI container. If your desktop environment lacks graphical interface display servers, it will gracefully fallback to terminal hosting mode, printing a local browser link (`http://127.0.0.1:<port>`) for manual testing.*

---

## 📦 Packaging Instructions

To bundle the application into a single standalone executable using **PyInstaller**:

### Windows (generate `.exe`):
```cmd
pyinstaller --noconsole --onefile --add-data "templates;templates" --add-data "static;static" app.py
```

### Linux & macOS:
```bash
pyinstaller --noconsole --onefile --add-data "templates:templates" --add-data "static:static" app.py
```

*Note: The compiled binary will be placed inside the `dist/` folder.*

---

## ⚠️ Disclaimer
This project is developed strictly for **educational and research purposes** as part of a cybersecurity academic internship. Use responsibly.

---

## 👨‍💻 Developer Credit
**Developed by Tejas Anil Gavade**  
*Prodigy InfoTech Cybersecurity Intern*  

Tagging: #ProdigyInfoTech