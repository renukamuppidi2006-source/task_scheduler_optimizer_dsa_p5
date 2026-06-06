from db import (
    create_database,
    seed_tasks
)

create_database()
seed_tasks()

print("Database Ready")