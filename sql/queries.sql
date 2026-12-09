-- Example queries for the Student Database Management System
USE student_db;

-- 1. Read: display all students
SELECT * FROM students;

-- 2. Filter and sort students
SELECT student_id, first_name, last_name, email
FROM students
WHERE department_id = 1
ORDER BY last_name ASC;

-- 3. Search by student ID
SELECT *
FROM students
WHERE student_id = 1001;

-- 4. Create: add a student (use an unused ID and email)
INSERT INTO students
(student_id, first_name, last_name, email, date_of_birth, department_id, admission_date)
VALUES
(1005, 'Rohan', 'Verma', 'rohan.verma@example.com', '2005-09-14', 2, '2025-08-01');

-- 5. Update: change a student's email
UPDATE students
SET email = 'rohan.v@example.com'
WHERE student_id = 1005;

-- 6. Delete: remove the sample student
DELETE FROM students
WHERE student_id = 1005;

-- 7. INNER JOIN: list students with their department names
SELECT s.student_id, s.first_name, s.last_name, d.department_name
FROM students AS s
INNER JOIN departments AS d ON s.department_id = d.department_id
ORDER BY s.student_id;

-- 8. JOIN across students, enrollments, and courses
SELECT s.first_name, s.last_name, c.course_name, e.marks
FROM enrollments AS e
INNER JOIN students AS s ON e.student_id = s.student_id
INNER JOIN courses AS c ON e.course_id = c.course_id
ORDER BY s.student_id, c.course_name;

-- 9. Aggregate functions and GROUP BY
SELECT d.department_name, COUNT(s.student_id) AS student_count
FROM departments AS d
LEFT JOIN students AS s ON d.department_id = s.department_id
GROUP BY d.department_id, d.department_name
ORDER BY student_count DESC;

-- 10. Average marks by course
SELECT c.course_name, ROUND(AVG(e.marks), 2) AS average_marks
FROM courses AS c
LEFT JOIN enrollments AS e ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name;

-- 11. HAVING: courses with average marks of at least 80
SELECT c.course_name, ROUND(AVG(e.marks), 2) AS average_marks
FROM courses AS c
INNER JOIN enrollments AS e ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name
HAVING AVG(e.marks) >= 80;

-- 12. Subquery: students scoring above the overall average
SELECT DISTINCT s.student_id, s.first_name, s.last_name
FROM students AS s
INNER JOIN enrollments AS e ON s.student_id = e.student_id
WHERE e.marks > (SELECT AVG(marks) FROM enrollments WHERE marks IS NOT NULL);

-- 13. Create a reusable view of student course results
CREATE OR REPLACE VIEW student_course_results AS
SELECT s.student_id, CONCAT(s.first_name, ' ', s.last_name) AS student_name,
       c.course_name, e.marks
FROM enrollments AS e
INNER JOIN students AS s ON e.student_id = s.student_id
INNER JOIN courses AS c ON e.course_id = c.course_id;

-- 14. Query the view
SELECT * FROM student_course_results;
