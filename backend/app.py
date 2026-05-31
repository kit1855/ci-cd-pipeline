from flask import Flask, jsonify
import psycopg2
import os

app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        host='database',
        database='appdb',
        user='user',
        password='password'
    )
    return conn

@app.route('/')
def home():
    return jsonify({"message": "API is running", "status": "ok"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})

@app.route('/db-check')
def db_check():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT 1')
        cur.close()
        conn.close()
        return jsonify({"database": "connected"})
    except Exception as e:
        return jsonify({"database": "error", "details": str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
