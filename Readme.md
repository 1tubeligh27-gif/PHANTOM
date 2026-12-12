

I built **PHANTOM** as a personal portfolio website using **Flask** and **SQLite**. Instead of making everything completely public, visitors can quickly create an account and log in to unlock and browse the portfolio.

![Login page](static/login.png)

## ✨ What's inside
- 📝 **One-page login & signup** — Both forms sit on the same page and slide back and forth using pure CSS. No JavaScript needed.
- 🔒 **Proper password security** — Passwords get hashed with `werkzeug` (`scrypt`), so nothing sensitive is ever saved as plain text.
- 🍪 **Session-gated pages** — The portfolio stays locked until you sign in, and hitting logout wipes your session clean.
- 📱 **Works everywhere** — Designed to look good whether you're viewing it on a phone or a desktop monitor.

## 🛠️ Built with
- **Python & Flask** for the backend logic
- **SQLite** to handle user data
- **HTML, CSS & Jinja2** for the templates and styling

## 🚀 Try it locally

1. **Clone the repo**
   ```bash
   git clone https://github.com
   cd PHANTOM
   ```

2. **Install Flask**
   ```bash
   pip install flask
   ```

3. **Fire up the app**
   ```bash
   python login.py
   ```

4. **Open your browser**
   Go to `http://127.0.0.1:5000` and create an account to take a look around.




   Visit `http://127.0.0.1:5000`

