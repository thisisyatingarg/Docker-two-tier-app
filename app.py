import os
from contextlib import contextmanager
from flask import Flask, render_template, request, redirect, url_for, abort
from flask_mysqldb import MySQL

app = Flask(__name__)

# Configure MySQL from environment variables
app.config['MYSQL_HOST'] = os.environ.get('MYSQL_HOST', 'localhost')
app.config['MYSQL_USER'] = os.environ.get('MYSQL_USER', 'default_user')
app.config['MYSQL_PASSWORD'] = os.environ.get('MYSQL_PASSWORD', 'default_password')
app.config['MYSQL_DB'] = os.environ.get('MYSQL_DB', 'default_db')

# Initialize MySQL
mysql = MySQL(app)


@contextmanager
def cursor_context():
    cur = None
    try:
        cur = mysql.connection.cursor()
        yield cur
        mysql.connection.commit()
    except Exception:
        mysql.connection.rollback()
        raise
    finally:
        if cur is not None:
            cur.close()


@app.route('/')
def hello():
    try:
        with cursor_context() as cur:
            cur.execute('SELECT message FROM messages')
            messages = cur.fetchall()
    except Exception:
        abort(500)
    return render_template('index.html', messages=messages)

@app.route('/submit', methods=['POST'])
def submit():
    new_message = request.form.get('new_message')
    try:
        with cursor_context() as cur:
            cur.execute('INSERT INTO messages (message) VALUES (%s)', [new_message])
    except Exception:
        abort(500)
    return redirect(url_for('hello'))

if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', '0').lower() in ('1', 'true', 'yes', 'on')
    app.run(host='0.0.0.0', port=5000, debug=debug_mode)

