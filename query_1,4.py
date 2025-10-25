import sqlite3

# Открываем файл с SQL-запросом
with open('query_1.sql', 'r', encoding='utf-8') as f:
    sql = f.read()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

cursor.execute(sql)
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()