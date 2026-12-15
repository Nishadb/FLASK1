from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash
from database import get_connection

app = Flask(__name__, template_folder='temp', static_folder='design')
app.secret_key = "Nishad2008"

@app.route('/')
def home():
    return render_template('registration.html')

@app.route('/register', methods=['POST'])
def register():
    email = request.form['email']
    username = request.form['username']
    password = request.form['password']

    hashed_password = generate_password_hash(password)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (email, username, password_hash) VALUES (%s, %s, %s)", (email, username, hashed_password))
    conn.commit()
    user_id = cursor.lastrowid

    cursor.close()
    conn.close()

    session['user_id'] = user_id

    return redirect('/welcome')

@app.route('/welcome')
def welcome():
    if 'user_id' not in session:
        return redirect('/')
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE id = %s", (session['user_id'],))
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('welcome.html', user=user)

if __name__ == '__main__':
    app.run(debug=True)