import os
from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL

app = Flask(__name__)

# Configure MySQL from environment variables
app.config['MYSQL_HOST'] = os.environ.get('MYSQL_HOST')
app.config['MYSQL_USER'] = os.environ.get('MYSQL_USER')
app.config['MYSQL_PASSWORD'] = os.environ.get('MYSQL_PASSWORD')
app.config['MYSQL_DB'] = os.environ.get('MYSQL_DB')

required_mysql_config = ['MYSQL_HOST', 'MYSQL_USER', 'MYSQL_PASSWORD', 'MYSQL_DB']
missing_mysql_config = [key for key in required_mysql_config if not app.config.get(key)]
if missing_mysql_config:
    raise RuntimeError(f"Missing required MySQL configuration: {', '.join(missing_mysql_config)}")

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
        app.logger.exception('Failed to read messages from the database')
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
        app.logger.exception('Failed to write message to the database')
        mysql.connection.rollback()
        return render_template('index.html', messages=[], error='Database unavailable'), 503
    finally:
        if cur is not None:
            cur.close()

if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', 'false').lower() in ('1', 'true', 'yes', 'on')
    app.run(host='0.0.0.0', port=5000, debug=debug_mode)

