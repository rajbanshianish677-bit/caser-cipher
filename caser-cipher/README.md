# 🔐 Caesar Cipher

> Encrypt, decrypt, and crack messages with one of history's oldest ciphers — in your terminal or in the browser.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white)](https://pytest.org)
[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new)

---

## ✨ Features

- 🔒 **Encrypt** any message with a custom shift key (0–25)
- 🔓 **Decrypt** ciphertext when you know the key
- 💥 **Crack** mode — brute-force all 26 shifts when the key is unknown
- 🎨 Preserves case; digits, spaces & punctuation pass through untouched
- 🌐 **Web UI + serverless API** — deployable to Vercel in one click
- ✅ Fully tested with `pytest`

## 🧠 How It Works

Each letter is shifted by a fixed number of positions in the alphabet,
wrapping around from **Z → A**:

```
Plaintext:   H e l l o
Shift:       +3
Ciphertext:  K h o o r
```

Case is preserved; everything else (digits, spaces, punctuation) is left unchanged.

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

## ☁️ Run on Vercel

The project is structured for Vercel: a static frontend in `public/` and
Python serverless functions in `api/`.

```bash
# Install the Vercel CLI
npm i -g vercel

# Run locally (serves the web UI + API)
vercel dev

# Deploy
vercel
```

Or click the **Deploy with Vercel** button above to deploy from GitHub.

## 🧪 Run Tests

```bash
python -m pytest test_caesar.py -v
```

## 📁 Project Structure

```
├── caesar.py        # Core cipher logic (encrypt, decrypt, brute force)
├── caesar_cli.py    # Command-line interface
├── test_caesar.py   # Test suite
├── api/             # Vercel serverless functions (Python)
└── public/          # Static web UI
```

---

<p align="center">Made with 🐍 Python · Deployed on ▲ Vercel</p>
