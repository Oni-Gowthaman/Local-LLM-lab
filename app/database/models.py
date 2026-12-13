# app/database/models.py
import sqlite3
from pathlib import Path

def init_db():
    Path("logs").mkdir(exist_ok=True)
    conn = sqlite3.connect("models.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS models
                 (id INTEGER PRIMARY KEY, name TEXT, modified TEXT, size TEXT)""")
    c.execute("""CREATE TABLE IF NOT EXISTS benchmarks
                     (id INTEGER PRIMARY KEY, model_name TEXT, prompt TEXT, 
                      response_time REAL, tokens INTEGER, timestamp DATETIME)""")
    conn.commit()
    conn.close()

def save_model(name, modified, size):
    conn = sqlite3.connect("models.db")
    c = conn.cursor()
    c.execute("INSERT INTO models (name, modified, size) VALUES (?, ?, ?)", 
              (name, modified, size))
    conn.commit()
    conn.close()

def get_all_models():
    init_db()  # Ensure the database and table exist
    conn = sqlite3.connect("models.db")
    c = conn.cursor()
    c.execute("SELECT * FROM models")
    models = c.fetchall()
    conn.close()
    return models

# app/database/models.py
def save_benchmark(model_name, prompt, response_time, tokens):
    conn = sqlite3.connect("models.db")
    c = conn.cursor()
    c.execute("""
        INSERT INTO benchmarks (model_name, prompt, response_time, tokens, timestamp)
        VALUES (?, ?, ?, ?, datetime('now'))
    """, (model_name, prompt, response_time, tokens))
    conn.commit()
    conn.close()

