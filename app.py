import os
from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL

app = Flask(__name__)

# Configure MySQL from environment variables
mysql_host = os.environ.get('MYSQL_HOST')
mysql_user = os.environ.get('MYSQL_USER')
mysql_password = os.environ.get('MYSQL_PASSWORD')
mysql_db = os.environ.get('MYSQL_DB')

if not all([mysql_host, mysql_user, mysql_password, mysql_db]):
    raise RuntimeError('MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, and MYSQL_DB must be set')

app.config['MYSQL_HOST'] = mysql_host
app.config['MYSQL_USER'] = mysql_user
app.config['MYSQL_PASSWORD'] = mysql_password
app.config['MYSQL_DB'] = mysql_db

# Initialize MySQL
mysql = MySQL(app)

@app.route('/')
def hello():
    try:
        cur = mysql.connection.cursor()
        try:
            cur.execute('SELECT message FROM messages')
            messages = cur.fetchall()
        finally:
            cur.close()
        return render_template('index.html', messages=messages)
    except Exception:
        return 'Database error', 500

@app.route('/submit', methods=['POST'])
def submit():
    new_message = request.form.get('new_message')
    try:
        cur = mysql.connection.cursor()
        try:
            cur.execute('INSERT INTO messages (message) VALUES (%s)', [new_message])
            mysql.connection.commit()
        finally:
            cur.close()
        return redirect(url_for('hello'))
    except Exception:
        return 'Database error', 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)

