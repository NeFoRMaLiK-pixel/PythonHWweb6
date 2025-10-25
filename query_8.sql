-- Найти средний балл, который ставит определенный преподаватель по своим предметам 
SELECT AVG(g.grade) AS avg_grade
FROM students_grades g
JOIN subjects sub ON g.subject_id = sub.id
WHERE sub.teacher_id = :teacher_id;