-- Список курсов, которые студенту читает определенный преподаватель 
SELECT DISTINCT sub.id, sub.name
FROM subjects sub
JOIN students_grades g ON sub.id = g.subject_id
WHERE g.student_id = :student_id AND sub.teacher_id = :teacher_id;