import sqlite3
import os

DB_FILE = 'site.db'
SCHEMA_FILE = 'database/schema.sql'

def init_db():
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
        print(f"Removed existing {DB_FILE}")

    conn = sqlite3.connect(DB_FILE)
    with open(SCHEMA_FILE, 'r') as f:
        conn.executescript(f.read())
    
    conn.commit()
    conn.close()
    print(f"Initialized {DB_FILE} with {SCHEMA_FILE}")

if __name__ == '__main__':
    init_db()
