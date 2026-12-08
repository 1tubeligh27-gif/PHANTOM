import sqlite3
from flask import Flask, render_template, request, redirect, url_for,session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'CAPJACKEY&HOLLYWOODVAMPIRES'

conn = sqlite3.connect('users.db')
conn.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        email TEXT UNIQUE,
        password TEXT
    )
''')
conn.commit()
conn.close()

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        
        hashed_password = generate_password_hash(password := request.form['password'])

        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                (username, email, hashed_password)
            )
            conn.commit()
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            return "That email is already registered! <a href='/login'>Go back</a>"
        finally:
            conn.close()

    return render_template('login.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email=?", (email,))
        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user[3], password):
            session['user_id'] = user[0]
            session['username'] = user[1]
            return redirect(url_for('portfolio'))
        else:
            return "Invalid email or password! <a href='/login'>Try again</a>"

    return render_template('login.html')


@app.route('/portfolio')
def portfolio():
    if request.args.get('logout'):
        session.clear()
        return redirect(url_for('login'))
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('portfolio.html')

if __name__ == '__main__':
    app.run(debug=True)
