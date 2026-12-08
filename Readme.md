# 👻 PHANTOM — Portfolio with Login

A personal portfolio website built with **Flask** and **SQLite**. Visitors create an account and log in to view my portfolio.

🔗 **Live demo:** ✏️ add your link here

![Login page] (login.png)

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

## 🚀 Run It Yourself
```bash
git clone https://github.com/1tubeligh27-gif/Simple_web.git
cd Simple_web
pip install flask
python login.py
```
Then open **http://127.0.0.1:5000** in your browser.

## 📂 Project Structure
```
Simple_web/
├── login.py            # Flask app: routes, database, sessions
├── templates/
│   ├── login.html      # Login + register page
│   └── portfolio.html  # Portfolio page
└── static/
    ├── login.css
    └── portfolio.css
```

## 📚 What I Learned
- How Flask routes and templates work
- Storing users in SQLite and hashing passwords
- Using sessions to protect pages
- ✏️ add one thing that was hard for you

## 🤖 AI Use
I built the original app myself. I used Ai to review my code and explain how to add session-based login protection, which I then wrote myself.

## 👤 Author
**Abhi Kshetri (CAPJACK)** — Grade 11 student learning to become a software engineer
- GitHub: [@1tubeligh27-gif](https://github.com/1tubeligh27-gif)
