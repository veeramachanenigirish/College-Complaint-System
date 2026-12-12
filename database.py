import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "complaints.db")


def _get_connection():
    """Return a SQLite connection to the complaints database."""
    return sqlite3.connect(DB_PATH)


def create_table():
    """Create the complaints table if it does not already exist."""
    conn = _get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                roll TEXT,
                department TEXT,
                category TEXT,
                title TEXT,
                description TEXT,
                status TEXT DEFAULT 'Pending'
            )
        """)
        conn.commit()
    finally:
        conn.close()


def add_complaint(name, roll, department, category, title, description):
    """Insert a new complaint and return its generated complaint ID."""
    conn = _get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO complaints
            (name, roll, department, category, title, description)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (name, roll, department, category, title, description),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def get_complaint(complaint_id):
    """Fetch a single complaint record by its numeric ID."""
    conn = _get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM complaints WHERE id = ?",
            (int(complaint_id),),
        )
        return cursor.fetchone()
    finally:
        conn.close()


def get_all_complaints():
    """Fetch all complaint records ordered from newest to oldest."""
    conn = _get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM complaints ORDER BY id DESC")
        return cursor.fetchall()
    finally:
        conn.close()


def update_status(complaint_id, status):
    """Update the status of an existing complaint by ID."""
    conn = _get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE complaints SET status = ? WHERE id = ?",
            (status, int(complaint_id)),
        )
        conn.commit()
        return cursor.rowcount > 0
    finally:
        conn.close()


def get_complaint_statistics():
    """Return (total, pending, in_progress, resolved) complaint counts."""
    conn = _get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT
                COUNT(*),
                COALESCE(SUM(CASE WHEN status = 'Pending' THEN 1 ELSE 0 END), 0),
                COALESCE(SUM(CASE WHEN status = 'In Progress' THEN 1 ELSE 0 END), 0),
                COALESCE(SUM(CASE WHEN status = 'Resolved' THEN 1 ELSE 0 END), 0)
            FROM complaints
        """)
        total, pending, progress, resolved = cursor.fetchone()
        return total, pending, progress, resolved
    finally:
        conn.close()
