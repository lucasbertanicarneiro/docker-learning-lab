from flask import Flask, jsonify
import psycopg2
import os

app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        host=os.environ.get("DB_HOST"),
        database=os.environ.get("DB_NAME"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD")
    )
    return conn

@app.route("/")
def index():
    return jsonify({"status": "ok", "message": "API rodando!"})

@app.route("/health")
def health():
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({"status": "ok", "db": "conectado!"})
    except Exception as e:
        return jsonify({"status": "erro", "db": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)


