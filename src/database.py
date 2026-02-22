"""Base de datos para gestión de tareas."""
import sqlite3
import os

DB_PATH = os.path.expanduser(f"~/.config/zen-tasks/tasks.db")

def init_db():
    """Inicializa la base de datos de tareas."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT DEFAULT 'medium',
            category TEXT DEFAULT 'general',
            due_date TEXT,
            status TEXT DEFAULT 'pending',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            completed_at TEXT
        )
    ''')
    conn.commit()
    conn.close()

def get_connection():
    """Retorna conexión a la base de datos."""
    return sqlite3.connect(DB_PATH)
