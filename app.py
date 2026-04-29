from flask import Flask, jsonify
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app) # Enable CORS for frontend access

DATABASE_FILE = 'database.db'

def init_db():
    if not os.path.exists(DATABASE_FILE):
        conn = sqlite3.connect(DATABASE_FILE)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            );
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                product_id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_name TEXT NOT NULL,
                price REAL NOT NULL,
                user_id INTEGER,
                FOREIGN KEY (user_id) REFERENCES users(id)
            );
        ''')
        conn.commit()
        conn.close()
        print(f"Created and initialized {DATABASE_FILE}")

def get_db_connection():
    conn = sqlite3.connect(DATABASE_FILE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/api/schema')
def get_database_schema():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    schema = {
        "tables": []
    }

    # Get table names
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    for table_row in tables:
        table_name = table_row['name']
        table_info = {
            "name": table_name,
            "columns": []
        }

        # Get column info for each table
        cursor.execute(f"PRAGMA table_info({table_name});")
        columns = cursor.fetchall()

        for col_row in columns:
            column_info = {
                "name": col_row['name'],
                "type": col_row['type'],
                "nullable": bool(not col_row['notnull']),
                "primary_key": bool(col_row['pk'])
            }
            table_info["columns"].append(column_info)
        schema["tables"].append(table_info)
    
    conn.close()
    return jsonify(schema)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
