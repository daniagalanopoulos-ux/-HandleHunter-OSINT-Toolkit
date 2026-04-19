# 🕵️ HandleHunter — OSINT Toolkit

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-red?style=flat-square&logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

HandleHunter is a modular Open Source Intelligence (OSINT) toolkit designed for investigating IP addresses, enumerating usernames across social platforms, and profiling email domains through live DNS lookups. It is available as both a web-based interface built with Streamlit and a command-line interface for terminal-based workflows.

---

## 🔍 Modules

| Module | Description |
|---|---|
| **IP Investigator** | Resolves geolocation data for a given public IP address, including country, city, and ISP |
| **Username Hunter** | Checks for the existence of a username across GitHub, Reddit, and Pinterest; provides direct links for LinkedIn and Facebook which block automated requests |
| **Email Profiler** | Extracts the domain from a target email address and performs a live DNS MX record lookup to identify the mail provider |

---

## 🗂️ Project Structure

```
handlehunter/
│
├── app.py               # Streamlit web interface
├── cli.py               # Command-line interface
├── ip_module.py         # IP geolocation logic
├── username_module.py   # Username enumeration logic
└── email_module.py      # Email domain / DNS lookup logic
```

---

## ⚙️ Installation

**Clone the repository:**
```bash
git clone https://github.com/YOUR_USERNAME/HandleHunter-OSINT-Toolkit.git
cd HandleHunter-OSINT-Toolkit
```

**Create and activate a virtual environment:**
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

**Install dependencies:**
```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

### 🖥️ Web Interface

```bash
streamlit run app.py
```

Navigate to `http://localhost:8501` in your browser. The interface is organized into three tabs, one per module.

### 💻 Command-Line Interface

```bash
# Investigate an IP address
python cli.py -i 8.8.8.8

# Enumerate a username
python cli.py -u torvalds

# Profile an email domain
python cli.py -e user@protonmail.com

# Run multiple modules in a single command
python cli.py -i 8.8.8.8 -u torvalds -e user@protonmail.com

# Display help
python cli.py --help
```

**Sample output:**
```
========================================
IP INVESTIGATOR
========================================
[+] SUCCESS: Target Located
    Country: United States
    City:    Mountain View
    ISP:     Google LLC

========================================
USERNAME HUNTER
========================================
[+] GitHub:    FOUND — https://github.com/torvalds
[-] Pinterest: Not Found
[!] LinkedIn:  Automated access blocked — verify manually
[!] Facebook:  Automated access blocked — verify manually

========================================
EMAIL PROFILER
========================================
[+] Domain: protonmail.com
    MX Records:
    - mail.protonmail.ch
    - mailsec.protonmail.ch
```

---

## 🔬 Technical Notes

**IP geolocation** is powered by the [ip-api.com](http://ip-api.com) service and requires no API key. It supports any routable public IP address.

**Username enumeration** spoofs a browser `User-Agent` header to improve response accuracy. LinkedIn and Facebook are excluded from automated requests as both platforms return non-standard responses (HTTP 999 and login redirects respectively). Profile URLs are still generated for manual verification.

**Email profiling** uses the `dnspython` library to perform live MX record lookups. Common providers can be identified by their mail server hostnames: `google.com` indicates Google Workspace, `outlook.com` indicates Microsoft 365, and `protonmail.ch` indicates ProtonMail.

---

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `streamlit` | Web interface |
| `requests` | HTTP requests for IP and username modules |
| `dnspython` | DNS resolution for email profiling |

---

## ⚠️ Disclaimer

This tool is intended strictly for **educational purposes and authorized security research**. Users are solely responsible for ensuring their use complies with applicable laws and regulations. The author assumes no liability for misuse of this software.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
