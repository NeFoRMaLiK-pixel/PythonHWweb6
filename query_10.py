import sqlite3

student_id = 8  # Замените на нужный id предмета
teacher_id = 4  # Замените на нужный id предмета

with open('query_10.sql', 'r', encoding='utf-8') as f:
    sql = f.read()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

cursor.execute(sql, {"student_id": student_id , "teacher_id": teacher_id})
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()