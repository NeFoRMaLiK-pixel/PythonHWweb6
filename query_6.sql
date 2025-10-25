-- Найти список студентов в определенной группе 
SELECT s.id, s.name
FROM students s
JOIN students_grades g ON s.id = g.student_id
WHERE g.group_id = :group_id
GROUP BY s.id, s.name;