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


@app.route('/')
def hello():
    cur = None
    try:
        cur = mysql.connection.cursor()
        cur.execute('SELECT message FROM messages')
        messages = cur.fetchall()
        return render_template('index.html', messages=messages)
    except Exception:
        app.logger.exception('Failed to load messages from the database')
        return render_template('index.html', messages=[]), 503
    finally:
        if cur is not None:
            cur.close()


@app.route('/submit', methods=['POST'])
def submit():
    new_message = request.form.get('new_message')
    cur = None
    try:
        cur = mysql.connection.cursor()
        cur.execute('INSERT INTO messages (message) VALUES (%s)', [new_message])
        mysql.connection.commit()
        return redirect(url_for('hello'))
    except Exception:
        if mysql.connection:
            mysql.connection.rollback()
        app.logger.exception('Failed to save message to the database')
        return redirect(url_for('hello'))
    finally:
        if cur is not None:
            cur.close()


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
