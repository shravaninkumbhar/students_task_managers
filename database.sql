create database students_task_managers;

use students_task_managers;

create table students
(
student_id int primary key auto_increment,
first_name varchar(100),
last_name varchar(100),
gender varchar(20),
mobile_number varchar(20),
email varchar(100),
course_name varchar(100),
admission_date date
);

insert into students
(
first_name,
last_name,
gender,
mobile_number,
email,
course_name,
admission_date
)
values
(
'Rahul',
'Patil',
'Male',
'9845672345',
'rahul@test.com',
'Python',
curdate()
);

select*from students;

insert into students
(
first_name,
last_name,
gender,
mobile_number,
email,
course_name,
admission_date
)
values
(
'Shravani',
'Kumbhar',
'Female',
'9422842312',
'shravaninkumbhar026@gmail.com',
'Python',
curdate()
);

select*from students;

CREATE TABLE attendance
(
	attendance_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    attendance_date DATE,
    attendance_status VARCHAR(20),
    remarks TEXT,
    FOREIGN KEY(student_id)
    REFERENCES students(student_id)
);
    
 create table tasks
 (
	task_id int auto_increment primary key,
    task_name varchar(100) not null,
    due_date date,
    maximum_marks int not null default 100
 );
 
 show tables;
 
 describe tasks;
 
 alter table tasks
 add column task_description text;
 
use students_task_managers;
Create Table student_tasks
(
student_task_id int primary key auto_increment,
student_id int,
task_id int,
marks_obtained int,
submission_date date,
submission_status varchar(50),
remarks text ,
foreign key (student_id)
references students(student_id),
foreign key (task_id)
references tasks(task_id)
);

use students_task_managers;
create table users
(
	user_id int primary key auto_increment,
    username varchar(100),
    password varchar(100),
    full_name varchar(200)
);
INSERT INTO users
(
username,
password,
full_name
)
VALUES
(
'admin',
'admin123',
'System administrater'
);
show tables;