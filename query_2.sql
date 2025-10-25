-- Найти студента с самым высоким средним баллом по определенному предмету (subject_id)
SELECT s.id, s.name, AVG(g.grade) AS avg_grade
FROM students s
JOIN students_grades g ON s.id = g.student_id
WHERE g.subject_id = :subject_id
GROUP BY s.id, s.name
ORDER BY avg_grade DESC
LIMIT 1;