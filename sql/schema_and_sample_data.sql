-- Student Database Management System
-- Database: MySQL 8.0+
-- Run this file first to create the database, tables, and sample records.

CREATE DATABASE IF NOT EXISTS student_db;
USE student_db;

CREATE TABLE IF NOT EXISTS departments (
    department_id INT PRIMARY KEY AUTO_INCREMENT,
    department_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS students (
    student_id INT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    date_of_birth DATE,
    department_id INT,
    admission_date DATE NOT NULL,
    CONSTRAINT fk_student_department
        FOREIGN KEY (department_id) REFERENCES departments(department_id)
);

CREATE TABLE IF NOT EXISTS courses (
    course_id INT PRIMARY KEY AUTO_INCREMENT,
    course_name VARCHAR(100) NOT NULL,
    credits INT NOT NULL CHECK (credits BETWEEN 1 AND 6)
);

CREATE TABLE IF NOT EXISTS enrollments (
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    enrollment_date DATE NOT NULL,
    marks DECIMAL(5,2),
    PRIMARY KEY (student_id, course_id),
    CONSTRAINT fk_enrollment_student
        FOREIGN KEY (student_id) REFERENCES students(student_id),
    CONSTRAINT fk_enrollment_course
        FOREIGN KEY (course_id) REFERENCES courses(course_id),
    CONSTRAINT chk_marks CHECK (marks IS NULL OR marks BETWEEN 0 AND 100)
);

INSERT IGNORE INTO departments (department_name) VALUES
('Computer Science'), ('Information Technology'), ('Electronics');

INSERT IGNORE INTO students
(student_id, first_name, last_name, email, date_of_birth, department_id, admission_date)
VALUES
(1001, 'Aarav', 'Shah', 'aarav.shah@example.com', '2005-04-12', 1, '2023-08-01'),
(1002, 'Diya', 'Patel', 'diya.patel@example.com', '2004-11-23', 2, '2023-08-01'),
(1003, 'Kabir', 'Reddy', 'kabir.reddy@example.com', '2005-02-05', 1, '2024-08-01'),
(1004, 'Meera', 'Iyer', 'meera.iyer@example.com', '2004-07-19', 3, '2024-08-01');

INSERT INTO courses (course_name, credits)
SELECT 'Database Management Systems', 4
WHERE NOT EXISTS (SELECT 1 FROM courses WHERE course_name = 'Database Management Systems');

INSERT INTO courses (course_name, credits)
SELECT 'Java Programming', 3
WHERE NOT EXISTS (SELECT 1 FROM courses WHERE course_name = 'Java Programming');

INSERT INTO courses (course_name, credits)
SELECT 'Data Structures', 4
WHERE NOT EXISTS (SELECT 1 FROM courses WHERE course_name = 'Data Structures');

INSERT IGNORE INTO enrollments (student_id, course_id, enrollment_date, marks)
SELECT 1001, course_id, '2025-01-10', 88.50 FROM courses WHERE course_name = 'Database Management Systems';

INSERT IGNORE INTO enrollments (student_id, course_id, enrollment_date, marks)
SELECT 1001, course_id, '2025-01-10', 91.00 FROM courses WHERE course_name = 'Java Programming';

INSERT IGNORE INTO enrollments (student_id, course_id, enrollment_date, marks)
SELECT 1002, course_id, '2025-01-11', 79.00 FROM courses WHERE course_name = 'Database Management Systems';

INSERT IGNORE INTO enrollments (student_id, course_id, enrollment_date, marks)
SELECT 1003, course_id, '2025-01-12', 95.00 FROM courses WHERE course_name = 'Data Structures';
