DROP TABLE students;
USE school;
CREATE TABLE students(
name VARCHAR(50),
rollno INT,
department VARCHAR(30),
age INT,
marks INT
);
INSERT INTO students
 VALUES
("VICKY",101,"AIDS",18,88),
("DHIENSH",102,"MECH",19,92),
("RAJA",103,"CSE",17,76),
("RAM",104,"ECE",19,85),
("HARISH",105,"CSE",20,96);
SELECT * FROM students;
SELECT name,age,department FROM students WHERE age=17 AND department="CSE";
SELECT name,department FROM students WHERE department="CSE" OR department="ECE";
SELECT name,department,marks FROM students WHERE marks!=96;
SELECT name FROM students WHERE name LIKE '%H';
SELECT name,marks FROM students WHERE marks BETWEEN 80 AND 90;
SELECT name,department FROM students WHERE department IN ("CSE");
SELECT name,department,marks,
       CASE
           WHEN marks>=40 THEN 'PASS'
           ELSE 'FAIL'
	   END AS result
FROM students;

