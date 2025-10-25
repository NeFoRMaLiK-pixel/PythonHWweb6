-- Найти оценки студентов в отдельной группе по определенному предмету 
SELECT s.id, s.name, g.grade
FROM students s
JOIN students_grades g ON s.id = g.student_id
WHERE g.group_id = :group_id AND g.subject_id = :subject_id;