-- Найти какие курсы читает определенный преподаватель 
SELECT sub.id, sub.name
FROM subjects sub
WHERE sub.teacher_id = :teacher_id;