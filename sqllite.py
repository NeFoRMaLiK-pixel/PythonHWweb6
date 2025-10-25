import sqlite3
import faker
from faker import Faker

conn = sqlite3.connect('example.db')

cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS groups (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS teachers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS subjects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    teacher_id INTEGER NOT NULL,
    FOREIGN KEY (teacher_id) REFERENCES teachers(id)
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS students_grades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    group_id INTEGER NOT NULL,
    subject_id INTEGER NOT NULL,
    grade INTEGER NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (group_id) REFERENCES groups(id),
    FOREIGN KEY (subject_id) REFERENCES subjects(id)
)''')

fake = Faker()

for _ in range(30):
    name = fake.name()
    age = fake.random_int(min=18, max=25)
    cursor.execute('INSERT INTO students (name, age) VALUES (?, ?)', (name, age))

for name in ['A', 'B', 'C']:
    cursor.execute('INSERT INTO groups (name) VALUES (?)', (name,))

for _ in range(5):
    name = fake.name()
    age = fake.random_int(min=30, max=65)
    cursor.execute('INSERT INTO teachers (name, age) VALUES (?, ?)', (name, age))

subject_names = ['Math', 'Physics', 'Chemistry', 'Biology', 'History']
for i, name in enumerate(subject_names):
    teacher_id = i + 1
    cursor.execute('INSERT INTO subjects (name, teacher_id) VALUES (?, ?)', (name, teacher_id))

# Получаем всех студентов, группы и предметы
cursor.execute('SELECT id FROM students')
student_ids = [row[0] for row in cursor.fetchall()]

cursor.execute('SELECT id FROM groups')
group_ids = [row[0] for row in cursor.fetchall()]

cursor.execute('SELECT id FROM subjects')
subject_ids = [row[0] for row in cursor.fetchall()]

students_per_group = len(student_ids) // len(group_ids)
for i, group_id in enumerate(group_ids):
    group_students = student_ids[i*students_per_group : (i+1)*students_per_group]
    for student_id in group_students:
        for subject_id in subject_ids:
            grade = fake.random_int(min=1, max=5)
            cursor.execute(
                'INSERT INTO students_grades (student_id, group_id, subject_id, grade) VALUES (?, ?, ?, ?)',
                (student_id, group_id, subject_id, grade)
            )

conn.commit()
conn.close()


