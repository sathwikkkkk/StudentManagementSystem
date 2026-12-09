# SQL Student Database Management System

A beginner-friendly relational database project built with **MySQL 8.0+**. It models students, academic departments, courses, and course enrollments.

## Project structure

- `schema_and_sample_data.sql` — creates the database and related tables, defines primary/foreign keys and constraints, and inserts sample records.
- `queries.sql` — demonstrates common SQL operations and reporting queries.

## How to run

1. Install MySQL Server 8.0+ and open MySQL Workbench or the MySQL command-line client.
2. Open and execute `schema_and_sample_data.sql` first.
3. Open and execute `queries.sql` to try the examples.
4. Run the SELECT statements again after each INSERT, UPDATE, or DELETE to observe the changes.

## Database design

- **departments**: department details.
- **students**: student profile and department reference.
- **courses**: course names and credit values.
- **enrollments**: links students to courses and stores their marks.

The enrollments table uses a composite primary key so the same student cannot be enrolled in the same course twice.

## SQL concepts demonstrated

- DDL: CREATE DATABASE, CREATE TABLE, CREATE VIEW
- DML: INSERT, UPDATE, DELETE
- DQL: SELECT, WHERE, ORDER BY
- Joins: INNER JOIN and LEFT JOIN
- Aggregate functions: COUNT, AVG
- GROUP BY and HAVING
- Subqueries, aliases, constraints, primary keys, and foreign keys

## Note

This project was prepared with AI assistance as a learning sample. Execute the scripts, experiment with the queries, and understand the database design before presenting it as your work.
