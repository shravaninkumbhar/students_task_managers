from db_config import get_database_connection

connection = get_database_connection()
cursor = connection.cursor()

cursor.execute("SELECT DATABASE()")
print("Database:", cursor.fetchone())

cursor.execute("SHOW CREATE TABLE tasks")
result = cursor.fetchone()

print("Tasks Table Structure:")
print(result[1])

cursor.close()
connection.close()