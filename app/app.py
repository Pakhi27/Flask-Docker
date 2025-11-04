# app/app.py
import os
import time
from flask import Flask, jsonify
import pymysql

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_USER = os.getenv("MYSQL_USER", "user")
DB_PASS = os.getenv("MYSQL_PASSWORD", "password")
DB_NAME = os.getenv("MYSQL_DATABASE", "appdb")
DB_PORT = int(os.getenv("MYSQL_PORT", 3306))

def get_db_connection(retries=5, delay=3):
    for i in range(retries):
        try:
            conn = pymysql.connect(
                host=DB_HOST,
                user=DB_USER,
                password=DB_PASS,
                database=DB_NAME,
                port=DB_PORT,
                cursorclass=pymysql.cursors.DictCursor,
                autocommit=True
            )
            return conn
        except Exception as e:
            app.logger.info(f"DB connect failed ({i+1}/{retries}) - {e}")
            time.sleep(delay)
    raise Exception("Could not connect to DB")

@app.route("/")
def index():
    try:
        conn = get_db_connection()
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS visits (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    ts TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                ) ENGINE=InnoDB;
            """)
            cur.execute("INSERT INTO visits () VALUES ();")
            cur.execute("SELECT COUNT(*) AS visits FROM visits;")
            row = cur.fetchone()
            return jsonify({"status": "ok", "visits": row["visits"]})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
