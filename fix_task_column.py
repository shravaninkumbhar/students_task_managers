
from db_config import get_database_connection

connection = get_database_connection()
cursor = connection.cursor()

try:
    cursor.execute("""
        ALTER TABLE tasks
        ADD COLUMN task_description TEXT
    """)

    connection.commit()
    print("task_description column successfully added!")

except Exception as e:
    print("Error:", e)

finally:
    cursor.close()
    connection.close()
