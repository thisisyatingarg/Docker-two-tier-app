import os
from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL

app = Flask(__name__)

# Configure MySQL from environment variables
app.config['MYSQL_HOST'] = os.environ.get('MYSQL_HOST', 'localhost')
app.config['MYSQL_USER'] = os.environ.get('MYSQL_USER', 'default_user')
app.config['MYSQL_PASSWORD'] = os.environ.get('MYSQL_PASSWORD', 'default_password')
app.config['MYSQL_DB'] = os.environ.get('MYSQL_DB', 'default_db')

# Initialize MySQL
mysql = MySQL(app)
MAX_MESSAGE_LENGTH = 280


def get_message_cursor():
    return mysql.connection.cursor()


@app.route('/')
def hello():
    try:
        with get_message_cursor() as cur:
            cur.execute('SELECT message FROM messages')
            messages = cur.fetchall()
    except Exception:
        messages = []
    return render_template('index.html', messages=messages)


@app.route('/submit', methods=['POST'])
def submit():
    new_message = request.form.get('new_message', '')
    if not new_message or len(new_message) > MAX_MESSAGE_LENGTH:
        return redirect(url_for('hello'))

    try:
        with get_message_cursor() as cur:
            cur.execute('INSERT INTO messages (message) VALUES (%s)', [new_message])
            mysql.connection.commit()
    except Exception:
        mysql.connection.rollback()
        return redirect(url_for('hello'))

    return redirect(url_for('hello'))


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=bool(os.environ.get('FLASK_DEBUG')) and os.environ.get('FLASK_ENV') == 'development')

