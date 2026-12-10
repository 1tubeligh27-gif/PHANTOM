# 👻 PHANTOM

A personal portfolio website built with **Flask** and **SQLite**. Visitors create an account and log in to view the portfolio.

![Login page](static/login.png)

## ✨ Features
- 📝 **Register & Login** — one page that slides between the two forms (pure CSS, no JavaScript)
- 🔒 **Secure passwords** — hashed with `werkzeug` (scrypt), never stored as plain text
- 🍪 **Sessions** — the portfolio page is locked until you log in
- 🚪 **Logout** — clears your session
- 📱 **Responsive** — works on phones and desktops

## 🛠️ Built With
- Python + Flask
- SQLite
- HTML + CSS (Jinja2 templates)




## 🚀 Getting Started

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd PHANTOM
   ```

2. **Install dependencies:**
   ```bash
   pip install flask
   ```

3. **Run the app:**
   ```bash
   python login.py
   ```

4. **Open in your browser:**
   Visit `http://127.0.0.1:5000`

