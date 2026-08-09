# 🔐 Caesar Cipher

> Encrypt, decrypt, and crack messages with one of history's oldest ciphers — in your terminal, browser, or via API.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white)](https://pytest.org)
[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new)

---

## ✨ Features

| Mode           | Description                                       |
| -------------- | ------------------------------------------------- |
| 🔒 **Encrypt** | Hide a message with a custom shift key (0–25)     |
| 🔓 **Decrypt** | Reveal a message when you know the shift          |
| 💥 **Crack**   | Brute-force all 26 shifts when the key is unknown |

- Preserves case; digits, spaces & punctuation pass through untouched
- **Web UI** — clean, responsive, works offline (no data leaves your browser)
- **Serverless API** — three endpoints (`/api/encrypt`, `/api/decrypt`, `/api/crack`)
- **CLI** — scriptable terminal interface
- **Fully tested** with `pytest` (8 tests covering edge cases)

---

## 🧠 How It Works

Each letter is shifted by a fixed number of positions in the alphabet, wrapping from **Z → A**:

```
Plaintext:   H e l l o
Shift:       +3
Ciphertext:  K h o o r
```

Case is preserved; everything else (digits, spaces, punctuation) is left unchanged.

---

## 🚀 Quick Start (CLI)

```bash
# Encrypt (default shift is 3)
python caesar_cli.py encrypt "Hello World" --shift 3
# -> Khoor Zruog

# Decrypt with the same shift
python caesar_cli.py decrypt "Khoor Zruog" --shift 3
# -> Hello World

# Crack: try all 26 possible shifts when the key is unknown
python caesar_cli.py crack "Khoor Zruog"
```

**CLI help:**

```bash
python caesar_cli.py --help
```

---

## 🌐 Web UI

A clean, single-page interface that runs entirely in your browser — nothing you type ever leaves the page.

### Run locally

```bash
# From the project root
cd public && python3 -m http.server 8080
# Open http://localhost:8080
```

### UI walkthrough

1. **Pick a mode** — Encrypt, Decrypt, or Crack (segmented tabs)
2. **Enter your message** — the label adapts to the mode
3. **Set the shift** (Encrypt/Decrypt only) — slider with live preview
4. **See the result** — updates as you type; one-click copy
5. **Crack mode** — shows all 26 shifts in a scrollable table; copy any row

Switching tabs **clears the message** so you never accidentally carry text between modes.

---

## ☁️ Serverless API (Vercel)

The project includes three Python serverless functions under `api/`:

| Endpoint       | Method | Request Body                       | Response                                            |
| -------------- | ------ | ---------------------------------- | --------------------------------------------------- |
| `/api/encrypt` | POST   | `{"message": "Hello", "shift": 3}` | `{"result": "Khoor", "shift": 3}`                   |
| `/api/decrypt` | POST   | `{"message": "Khoor", "shift": 3}` | `{"result": "Hello", "shift": 3}`                   |
| `/api/crack`   | POST   | `{"message": "Khoor"}`             | `{"results": [{"shift": 0, "text": "Khoor"}, ...]}` |

All endpoints accept `application/json` and return `application/json`. Errors return `400` with `{"error": "..."}`.

### Local development with Vercel CLI

```bash
npm i -g vercel
vercel dev
# Serves the web UI + API at http://localhost:3000
```

### Deploy to Vercel

```bash
vercel
# Or click the "Deploy with Vercel" button at the top of this README
```

---

## 🧪 Run Tests

```bash
python -m pytest test_caesar.py -v
```

**Test coverage:**

- Basic encryption/decryption
- Alphabet wrapping (xyz + 3 → abc)
- Case preservation
- Non-letter characters unchanged
- Round-trip encrypt → decrypt
- Shifts larger than 26 (modulo)
- Zero shift = identity
- Brute-force contains original message

---

## 📁 Project Structure

```
caesar-cipher/
├── caesar.py           # Core cipher logic (encrypt, decrypt, brute_force)
├── caesar_cli.py       # Command-line interface (argparse)
├── test_caesar.py      # Pytest test suite (8 tests)
├── api/
│   ├── _caesar.py      # Shared cipher logic for API handlers
│   ├── encrypt.py      # POST /api/encrypt
│   ├── decrypt.py      # POST /api/decrypt
│   └── crack.py        # POST /api/crack
└── public/
    └── index.html      # Web UI (vanilla HTML/CSS/JS, no build step)
```

---

## 🛠 Tech Stack

- **Python 3.10+** — core logic, CLI, serverless functions
- **Vanilla HTML/CSS/JS** — zero-dependency web UI
- **Vercel** — serverless deployment (Python runtime)
- **pytest** — testing

---

## 📜 License

MIT — free to use, modify, and distribute.

---

<p align="center">Made with 🐍 Python · Runs in your terminal, browser, or the cloud</p>
