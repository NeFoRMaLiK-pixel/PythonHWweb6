import sqlite3

teacher_id = 4  # Замените на нужный id предмета

with open('query_8.sql', 'r', encoding='utf-8') as f:
    sql = f.read()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

cursor.execute(sql, {"teacher_id": teacher_id})
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()