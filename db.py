import sqlite3

def create_database():

    conn = sqlite3.connect(
        "database/scheduler.db"
    )

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY,
        name TEXT,
        priority INTEGER,
        deadline INTEGER,
        duration INTEGER,
        profit INTEGER
    )
    """)

    conn.commit()
    conn.close()

def seed_tasks():

    conn = sqlite3.connect(
        "database/scheduler.db"
    )

    cursor = conn.cursor()

    tasks = [

        ("Build API",5,15,4,100),

        ("Frontend",4,20,5,80),

        ("Testing",3,25,4,60),

        ("Deployment",2,30,3,50)

    ]

    cursor.executemany(
        """
        INSERT INTO tasks
        (
            name,
            priority,
            deadline,
            duration,
            profit
        )
        VALUES (?,?,?,?,?)
        """,
        tasks
    )

    conn.commit()
    conn.close()

def fetch_tasks():

    conn = sqlite3.connect(
        "database/scheduler.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks"
    )

    rows = cursor.fetchall()

    conn.close()

    return rows