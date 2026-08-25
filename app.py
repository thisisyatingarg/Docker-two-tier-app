import os
from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL

app = Flask(__name__)

# Configure MySQL from environment variables
app.config['MYSQL_HOST'] = os.environ.get('MYSQL_HOST')
app.config['MYSQL_USER'] = os.environ.get('MYSQL_USER')
app.config['MYSQL_PASSWORD'] = os.environ.get('MYSQL_PASSWORD')
app.config['MYSQL_DB'] = os.environ.get('MYSQL_DB')

required_db_settings = ('MYSQL_HOST', 'MYSQL_USER', 'MYSQL_PASSWORD', 'MYSQL_DB')
missing_db_settings = [setting for setting in required_db_settings if not os.environ.get(setting)]
if missing_db_settings:
    raise RuntimeError('Missing required database configuration: ' + ', '.join(missing_db_settings))

# Initialize MySQL
mysql = MySQL(app)

@app.route('/')
def hello():
    try:
        with mysql.connection.cursor() as cur:
            cur.execute('SELECT message FROM messages')
            messages = cur.fetchall()
    except Exception:
        app.logger.exception('Failed to load messages')
        return render_template('index.html', messages=[], error='Unable to load messages at this time.'), 503
    return render_template('index.html', messages=messages)

@app.route('/submit', methods=['POST'])
def submit():
    new_message = request.form.get('new_message', '')
    if not isinstance(new_message, str) or not new_message.strip() or len(new_message) > 500:
        return render_template('index.html', messages=[], error='Invalid message submitted.'), 400

    try:
        with mysql.connection.cursor() as cur:
            cur.execute('INSERT INTO messages (message) VALUES (%s)', [new_message.strip()])
        mysql.connection.commit()
    except Exception:
        mysql.connection.rollback()
        app.logger.exception('Failed to save message')
        return render_template('index.html', messages=[], error='Unable to save your message at this time.'), 503
    return redirect(url_for('hello'))

if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', 'false').lower() in ('1', 'true', 'yes', 'on')
    app.run(host='0.0.0.0', port=5000, debug=debug_mode)

