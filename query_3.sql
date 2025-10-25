-- Найти средний балл в группах по определенному предмету (subject_id)
SELECT gr.id, gr.name, AVG(g.grade) AS avg_grade
FROM groups gr
JOIN students_grades g ON gr.id = g.group_id
WHERE g.subject_id = :subject_id
GROUP BY gr.id, gr.name;