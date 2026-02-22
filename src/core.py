"""Funcionalidad core de gestión de tareas."""
from .database import get_connection
from datetime import datetime

def add_task(title, priority='medium', category='general', due_date=None, description=None):
    """Agrega una nueva tarea. Retorna el ID de la tarea creada."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO tasks (title, priority, category, due_date, description)
        VALUES (?, ?, ?, ?, ?)
    ''', (title, priority, category, due_date, description))
    task_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return task_id

def list_tasks(status='pending', category=None):
    """Lista tareas filtradas por estado y/o categoría."""
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM tasks WHERE status = ?"
    params = [status]
    if category:
        query += " AND category = ?"
        params.append(category)
    query += " ORDER BY priority DESC, created_at DESC"
    cursor.execute(query, params)
    tasks = cursor.fetchall()
    conn.close()
    return tasks

def complete_task(task_id):
    """Marca una tarea como completada."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE tasks 
        SET status = 'completed', completed_at = ?
        WHERE id = ?
    ''', (datetime.now().isoformat(), task_id))
    conn.commit()
    conn.close()

def delete_task(task_id):
    """Elimina permanentemente una tarea."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

def get_stats():
    """Retorna estadísticas de tareas."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT status, COUNT(*) FROM tasks GROUP BY status")
    stats = dict(cursor.fetchall())
    conn.close()
    return stats
