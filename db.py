import sqlite3

DB_NAME = "polymers.db"

def get_conn():
    conn = sqlite3.connect(DB_NAME)
    return conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS polymers (
            timestamp TEXT PRIMARY KEY,
            polymer TEXT NOT NULL
        );
    """)
    conn.commit()
    conn.close()
