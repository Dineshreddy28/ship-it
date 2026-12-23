import sqlite3
from contextlib import closing
from pathlib import Path

DB_FILE = Path(__file__).resolve().parent.parent / "tasks.db"


def init_db():
    with closing(sqlite3.connect(DB_FILE)) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                done INTEGER NOT NULL DEFAULT 0
            )
        """)
        db.commit()


def add_task(title):
    with closing(sqlite3.connect(DB_FILE)) as db:
        result = db.execute(
            "INSERT INTO tasks (title) VALUES (?)",
            (title,)
        )
        db.commit()
        return {"id": result.lastrowid, "title": title, "done": False}


def list_tasks():
    with closing(sqlite3.connect(DB_FILE)) as db:
        rows = db.execute(
            "SELECT id, title, done FROM tasks ORDER BY id"
        ).fetchall()
        return [
            {"id": task_id, "title": title, "done": bool(done)}
            for task_id, title, done in rows
        ]


def update_task(task_id, done):
    with closing(sqlite3.connect(DB_FILE)) as db:
        row = db.execute(
            "UPDATE tasks SET done = ? WHERE id = ? RETURNING id, title, done",
            (done, task_id),
        ).fetchone()
        db.commit()

        if row is None:
            return None

        return {
            "id": row[0],
            "title": row[1],
            "done": bool(row[2])
        }


def delete_task(task_id):
    with closing(sqlite3.connect(DB_FILE)) as db:
        result = db.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )
        db.commit()
        return result.rowcount == 1
