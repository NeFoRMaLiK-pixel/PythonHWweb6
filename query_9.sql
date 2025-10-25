-- Найти список курсов, которые посещает студент 
SELECT DISTINCT sub.id, sub.name
FROM subjects sub
JOIN students_grades g ON sub.id = g.subject_id
WHERE g.student_id = :student_id;