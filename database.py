import sqlite3
from task_manager.config import DATABASE_PATH

def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    return connection

    
def create_table():
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            task_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0
        )
        """
    )

    connection.commit()
    connection.close()

def initialize_database():
    create_table()

def add_task(name: str) -> int:
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO tasks (name, completed) VALUES (?, ?)",
        (name, 0)
    )

    connection.commit()
    task_id = cursor.lastrowid
    connection.close()
    return task_id


def get_tasks():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks")
    
    rows = cursor.fetchall()

    connection.close()
    return rows

def update_task(task_id: int, completed: bool) -> bool:
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE tasks SET completed = ? WHERE task_id = ?",
        (int(completed), task_id)
    )

    check = cursor.rowcount > 0

    connection.commit()
    connection.close()

    return check
    

def delete_task(task_id: int) -> bool:
    connection = get_connection()

    cursor = connection.cursor()
    cursor.execute("DELETE FROM tasks WHERE task_id = ?",
    (task_id,))

    check = cursor.rowcount > 0

    connection.commit()
    connection.close()
    return check
    
    
if __name__ == "__main__":
    initialize_database()

    task_id = add_task("Learn SQLite")
    print("Created:", task_id)

    print("All tasks:", get_tasks())

    print("Updated:", update_task(task_id, True))
    print("After update:", get_tasks())

    print("Deleted:", delete_task(task_id))
    print("After deletion:", get_tasks())