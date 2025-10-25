import sqlite3

subject_id = 4  # Замените на нужный id предмета

with open('query_2.sql', 'r', encoding='utf-8') as f:
    sql = f.read()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

cursor.execute(sql, {"subject_id": subject_id})
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()