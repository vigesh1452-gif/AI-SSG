DROP TABLE studentsCREATE TABLE Students (
    RollNo INT,
    Name VARCHAR(50),
    Age INT,
    Department VARCHAR(30),
    Marks INT
);

INSERT INTO Students VALUES
(101, 'Arun', 18, 'CSE', 85),
(102, 'Priya', 19, 'ECE', 92),
(103, 'Kavin', 18, 'IT', 76),
(104, 'Divya', 20, 'CSE', 88),
(105, 'Ravi', 19, 'ECE', 92);
select *from students;
select distinct department from students;
select *from students order by age asc;
select *from students order by marks desc;
select *from students limit 3;
select *from students where age>18;
select department,count(*) as totalstudents from students group by department having count(*)>1;
select count(*) as totalstudents from students;
select sum(marks) as totalmarks from students;
select avg(marks) as averagemarks from students;
select max(marks) as higestmarks from students;
select min(marks) as lowestmarks from students;
select max(marks) as higestmarks,min(marks) as lowestmarks from students;
CREATE TABLE Departments (
    DeptID INT PRIMARY KEY,
    DeptName VARCHAR(50)
);

CREATE TABLE StudentDetails (
    RollNo INT PRIMARY KEY,
    Name VARCHAR(50),
    DeptID INT,
    FOREIGN KEY (DeptID) REFERENCES Departments(DeptID)
);
insert into Departments values (1,"CSE"),(2,"ECE"),(3,"IT");
insert into StudentDetails values(1001,"THIRU",1),(1002,"YOGA",2),(1003,"NITHYA",3);
select *from StudentDetails;
insert into StudentDetails values(1001,"DARSHAN",1);
insert into StudentDetails values(1004,"YOKESH",4);
select department,avg(marks) as averagemarks from students group by department having avg(marks)>80;
select count(distinct age) as numberofdifferentage from students;
select name,department,marks from students order by marks desc limit 2;
select department,age,count(*) as pairs from students group by department,age;
select department,sum(marks) as totalmarks from students group by department having sum(marks)>170;
select department,avg(marks) as onlyececse from students where department in("ece","cse") group by department;
select department,sum(marks) as totalmarks from students where marks>=85 group by department;
select department,avg(marks) as avgmarks from students group by department order by avgmarks desc limit 1;