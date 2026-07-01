import os
from flask import Flask, request, redirect, render_template_string
import psycopg2

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        database=os.environ.get('DB_NAME', 'meubanco'),
        user=os.environ.get('DB_USER', 'postgres'),
        password=os.environ.get('DB_PASSWORD', 'senha'),
        port=5432
    )
try:
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('CREATE TABLE IF NOT EXISTS todos (id SERIAL PRIMARY KEY, task VARCHAR(255) NOT NULL);')
    conn.commit()
    cur.close()
    conn.close()
except Exception as e:
    pass

template = """
<!DOCTYPE html>
<html>
<head><title>To-Do List CI/CD</title></head>
<body>
    <h1>Lista de Tarefas - Versao 2.0</h1>
    <ul>
      {% for todo in todos %}
        <li>{{ todo[1] }}</li>
      {% endfor %}
    </ul>
    <form method="POST" action="/add">
      <input type="text" name="task" required>
      <button type="submit">Adicionar</button>
    </form>
</body>
</html>
"""

@app.route('/')
def index():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT * FROM todos ORDER BY id ASC;')
        todos = cur.fetchall()
        cur.close()
        conn.close()
    except:
        todos = []
    return render_template_string(template, todos=todos)

@app.route('/add', methods=['POST'])
def add():
    task = request.form['task']
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('INSERT INTO todos (task) VALUES (%s)', (task,))
        conn.commit()
        cur.close()
        conn.close()
    except:
        pass
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
