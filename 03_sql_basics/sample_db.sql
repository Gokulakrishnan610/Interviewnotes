-- =====================================================================
-- SAMPLE DATABASE used in EVERY example and practice problem.
-- Run once:   mysql -u root -p < sample_db.sql
-- Works on MySQL 8+ (window functions / CTEs need MySQL 8).
-- =====================================================================

DROP DATABASE IF EXISTS company;
CREATE DATABASE company;
USE company;

CREATE TABLE departments (
    dept_id   INT PRIMARY KEY,
    dept_name VARCHAR(50) NOT NULL UNIQUE,
    location  VARCHAR(50)
);

CREATE TABLE employees (
    emp_id     INT PRIMARY KEY AUTO_INCREMENT,
    name       VARCHAR(50)  NOT NULL,
    email      VARCHAR(100) NOT NULL UNIQUE,
    gender     CHAR(1)      CHECK (gender IN ('M', 'F')),
    salary     DECIMAL(10,2) NOT NULL CHECK (salary > 0),
    hire_date  DATE         NOT NULL,
    dept_id    INT,
    manager_id INT,
    FOREIGN KEY (dept_id)    REFERENCES departments(dept_id),
    FOREIGN KEY (manager_id) REFERENCES employees(emp_id)
);

CREATE TABLE projects (
    project_id   INT PRIMARY KEY,
    project_name VARCHAR(50) NOT NULL,
    budget       DECIMAL(12,2),
    dept_id      INT,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
);

-- many-to-many: one employee -> many projects, one project -> many employees
CREATE TABLE emp_projects (
    emp_id     INT,
    project_id INT,
    role       VARCHAR(20),
    PRIMARY KEY (emp_id, project_id),             -- composite key
    FOREIGN KEY (emp_id)     REFERENCES employees(emp_id),
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
);

INSERT INTO departments VALUES
(1, 'Engineering', 'Chennai'),
(2, 'Sales',       'Mumbai'),
(3, 'HR',          'Chennai'),
(4, 'Support',     'Bangalore');          -- has NO employees (useful for joins)

INSERT INTO employees (emp_id, name, email, gender, salary, hire_date, dept_id, manager_id) VALUES
(1,  'Arun',    'arun@company.com',    'M', 90000, '2019-03-10', 1,    NULL),
(2,  'Priya',   'priya@company.com',   'F', 75000, '2020-07-01', 1,    1),
(3,  'Karthik', 'karthik@company.com', 'M', 60000, '2021-01-15', 1,    1),
(4,  'Divya',   'divya@company.com',   'F', 60000, '2022-05-20', 1,    2),
(5,  'Rahul',   'rahul@company.com',   'M', 80000, '2018-11-05', 2,    NULL),
(6,  'Sneha',   'sneha@company.com',   'F', 55000, '2021-09-12', 2,    5),
(7,  'Vijay',   'vijay@company.com',   'M', 45000, '2023-02-01', 2,    5),
(8,  'Meena',   'meena@company.com',   'F', 70000, '2017-06-18', 3,    NULL),
(9,  'Suresh',  'suresh@company.com',  'M', 40000, '2023-08-08', 3,    8),
(10, 'Anitha',  'anitha@company.com',  'F', 50000, '2024-01-10', NULL, NULL);  -- no department

INSERT INTO projects VALUES
(101, 'CRM Revamp',   500000, 1),
(102, 'Mobile App',   300000, 1),
(103, 'Sales Portal', 200000, 2),
(104, 'Hiring Tool',  100000, 3),
(105, 'Chatbot',      150000, 4);         -- nobody works on it

INSERT INTO emp_projects VALUES
(1, 101, 'Lead'),
(2, 101, 'Developer'),
(2, 102, 'Developer'),
(3, 102, 'Developer'),
(4, 102, 'Tester'),
(5, 103, 'Lead'),
(6, 103, 'Analyst'),
(8, 104, 'Lead');
