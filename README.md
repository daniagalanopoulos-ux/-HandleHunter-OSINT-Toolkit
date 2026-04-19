# ⬡ HandleHunter — OSINT Toolkit

> *Open Source Intelligence, in your terminal or browser.*

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red?style=flat-square&logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

HandleHunter is a modular OSINT toolkit for investigating IP addresses, hunting usernames across social platforms, and profiling email domains via DNS records. It ships with both a sleek **Streamlit web interface** and a fast **command-line interface (CLI)**.

---

## 📸 Preview

> *Dark terminal UI — grid background, monospace fonts, green-on-black palette.*

---

## ✨ Features

| Module | What it does |
|---|---|
| 🌐 **IP Investigator** | Geolocates any public IP — returns country, city, and ISP |
| 👤 **Username Hunter** | Checks GitHub, Reddit, Pinterest; flags LinkedIn & Facebook for manual review |
| 📧 **Email Profiler** | Extracts the domain from an email and performs a live DNS MX record lookup |

---

## 📁 Project Structure

```
handlehunter/
│
├── app.py               # Streamlit web interface
├── cli.py               # Command-line interface
│
├── ip_module.py         # IP geolocation logic
├── username_module.py   # Username search logic
└── email_module.py      # Email / DNS lookup logic
```

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/handlehunter.git
cd handlehunter
```

### 2. Create a virtual environment *(recommended)*
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

**`requirements.txt`**
```
streamlit
requests
dnspython
```

---

## 🚀 Usage

### Option A — Web App

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`. Use the three tabs to access each module.

---

### Option B — CLI

```bash
# Investigate an IP
python cli.py -i 8.8.8.8

# Hunt a username
python cli.py -u torvalds

# Profile an email domain
python cli.py -e target@protonmail.com

# Run all three at once
python cli.py -i 8.8.8.8 -u torvalds -e target@protonmail.com

# Show help
python cli.py --help
```

**Example output:**
```
========================================
🌐 INITIALIZING IP INVESTIGATOR
========================================

[+] SUCCESS: Target Located
    Country: United States
    City:    Mountain View
    ISP:     Google LLC

========================================
👤 INITIALIZING USERNAME HUNTER
========================================

[+] GitHub:    FOUND (https://github.com/torvalds)
[-] Pinterest: Not Found
[⚠] LinkedIn:  Blocks automated scans — check manually
[⚠] Facebook:  Blocks automated scans — check manually

========================================
📧 INITIALIZING EMAIL PROFILER
========================================

[+] SUCCESS: Domain Extracted (protonmail.com)
    Mail Exchange (MX) Records:
    - mail.protonmail.ch
    - mailsec.protonmail.ch
```

---

## 🔍 Module Notes

**`ip_module.py`** — Uses the free [ip-api.com](http://ip-api.com) service. No API key required. Works on any public IP address.

**`username_module.py`** — Sends HTTP requests with a spoofed browser `User-Agent`. LinkedIn and Facebook are flagged as `MANUAL CHECK` because both platforms actively block automated requests (HTTP 999 / login redirects). The direct profile URL is still generated so you can verify in one click.

**`email_module.py`** — Uses `dnspython` for a live DNS MX record lookup. Useful for identifying email providers: `google.com` → Google Workspace, `outlook.com` → Microsoft 365, `protonmail.ch` → ProtonMail.

---

## ⚠️ Disclaimer

This tool is intended for **educational and ethical research purposes only**. Only investigate targets you have explicit permission to research. The author is not responsible for any misuse of this software.

---

## 📄 License

MIT — fork it, build on it, ship it.
