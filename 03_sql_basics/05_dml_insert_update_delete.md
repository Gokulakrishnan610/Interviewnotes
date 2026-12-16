# 05 – DML: INSERT, UPDATE, DELETE

DML changes the **rows**. It can be rolled back inside a transaction.

## 1. INSERT

```sql
-- 1. all columns, in table order
INSERT INTO departments VALUES (5, 'Finance', 'Delhi');

-- 2. named columns (recommended – safe if table order changes)
INSERT INTO departments (dept_id, dept_name, location) VALUES (6, 'Legal', 'Pune');

-- 3. many rows in one statement (faster)
INSERT INTO departments (dept_id, dept_name, location) VALUES
(7, 'Admin', 'Chennai'),
(8, 'Ops',   'Hyderabad');

-- 4. skip AUTO_INCREMENT / DEFAULT columns
INSERT INTO employees (name, email, gender, salary, hire_date, dept_id)
VALUES ('Kavin', 'kavin@company.com', 'M', 65000, '2024-06-01', 1);
SELECT LAST_INSERT_ID();          -- id generated for Kavin

-- 5. copy rows from another query
INSERT INTO emp_backup SELECT * FROM employees WHERE dept_id = 1;
```

### Handle duplicates (MySQL specials)
```sql
INSERT IGNORE INTO departments VALUES (1, 'Engineering', 'Chennai');   -- skip silently if PK exists

INSERT INTO departments (dept_id, dept_name, location) VALUES (1, 'Engineering', 'Coimbatore')
ON DUPLICATE KEY UPDATE location = VALUES(location);                   -- "upsert"

REPLACE INTO departments VALUES (1, 'Engineering', 'Chennai');          -- delete old row + insert new
```

## 2. UPDATE

```sql
UPDATE employees SET salary = 95000 WHERE emp_id = 1;

-- many columns
UPDATE employees SET salary = 62000, dept_id = 2 WHERE emp_id = 3;

-- calculation: 10% hike for Sales
UPDATE employees SET salary = salary * 1.10 WHERE dept_id = 2;

-- with CASE: different hike per department
UPDATE employees
SET salary = CASE
                WHEN dept_id = 1 THEN salary * 1.10
                WHEN dept_id = 2 THEN salary * 1.05
                ELSE salary
             END;

-- update using another table (JOIN)
UPDATE employees e
JOIN departments d ON e.dept_id = d.dept_id
SET e.salary = e.salary + 5000
WHERE d.location = 'Chennai';
```

> ⚠️ **UPDATE without WHERE changes every row.** MySQL Workbench has "safe update mode"
> (`SET SQL_SAFE_UPDATES = 1;`) which blocks UPDATE/DELETE without a key in WHERE.

## 3. DELETE

```sql
DELETE FROM employees WHERE emp_id = 10;
DELETE FROM employees WHERE salary < 45000;
DELETE FROM employees;                         -- ALL rows (structure stays)

-- delete using a join
DELETE e FROM employees e
JOIN departments d ON e.dept_id = d.dept_id
WHERE d.dept_name = 'HR';

-- delete with limit
DELETE FROM employees ORDER BY hire_date LIMIT 1;   -- oldest hire
```

Remember: you cannot delete a parent row that a child FK still points to (unless `ON DELETE CASCADE`).

## 4. Safe habit before any UPDATE/DELETE

```sql
-- Step 1: run SELECT with the same WHERE to see what will change
SELECT * FROM employees WHERE dept_id = 2;
-- Step 2: wrap in a transaction
START TRANSACTION;
UPDATE employees SET salary = salary * 1.1 WHERE dept_id = 2;
SELECT * FROM employees WHERE dept_id = 2;    -- check
ROLLBACK;   -- or COMMIT if correct
```

## Practice
1. Insert a project 106 'Analytics', budget 250000, dept 1.
   ```sql
   INSERT INTO projects VALUES (106, 'Analytics', 250000, 1);
   ```
2. Give Vijay (emp 7) a 15% raise.
   ```sql
   UPDATE employees SET salary = salary * 1.15 WHERE emp_id = 7;
   ```
3. Move Anitha into Support.
   ```sql
   UPDATE employees SET dept_id = 4 WHERE name = 'Anitha';
   ```
4. Delete all project assignments with role 'Tester'.
   ```sql
   DELETE FROM emp_projects WHERE role = 'Tester';
   ```
5. Increase budget by 10% for projects of departments in Chennai.
   ```sql
   UPDATE projects p JOIN departments d ON p.dept_id = d.dept_id
   SET p.budget = p.budget * 1.10
   WHERE d.location = 'Chennai';
   ```
