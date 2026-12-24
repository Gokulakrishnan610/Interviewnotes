# 05 – DML: INSERT, UPDATE, DELETE

DML changes the **rows**. It can be rolled back inside a transaction.

> Every example on this page starts again from the original sample tables.

## 1. INSERT

```sql
-- 1. all columns, in table order
INSERT INTO departments VALUES (5, 'Finance', 'Delhi');
```

<div class="io">
<div>

**`departments` before**

| dept_id | dept_name | location |
|---|---|---|
| 1 | Engineering | Chennai |
| 2 | Sales | Mumbai |
| 3 | HR | Chennai |
| 4 | Support | Bangalore |

</div>
<div>

**`departments` after**

| dept_id | dept_name | location |
|---|---|---|
| 1 | Engineering | Chennai |
| 2 | Sales | Mumbai |
| 3 | HR | Chennai |
| 4 | Support | Bangalore |
| 5 | Finance | Delhi |

</div>
</div>

```sql
-- 2. named columns (recommended – safe if table order changes)
INSERT INTO departments (dept_id, dept_name, location) VALUES (6, 'Legal', 'Pune');
```

<div class="io">
<div>

**`departments` before**

| dept_id | dept_name | location |
|---|---|---|
| 1 | Engineering | Chennai |
| 2 | Sales | Mumbai |
| 3 | HR | Chennai |
| 4 | Support | Bangalore |

</div>
<div>

**`departments` after**

| dept_id | dept_name | location |
|---|---|---|
| 1 | Engineering | Chennai |
| 2 | Sales | Mumbai |
| 3 | HR | Chennai |
| 4 | Support | Bangalore |
| 6 | Legal | Pune |

</div>
</div>

```sql
-- 3. many rows in one statement (faster)
INSERT INTO departments (dept_id, dept_name, location) VALUES
(7, 'Admin', 'Chennai'),
(8, 'Ops',   'Hyderabad');
```

<div class="io">
<div>

**`departments` before**

| dept_id | dept_name | location |
|---|---|---|
| 1 | Engineering | Chennai |
| 2 | Sales | Mumbai |
| 3 | HR | Chennai |
| 4 | Support | Bangalore |

</div>
<div>

**`departments` after**

| dept_id | dept_name | location |
|---|---|---|
| 1 | Engineering | Chennai |
| 2 | Sales | Mumbai |
| 3 | HR | Chennai |
| 4 | Support | Bangalore |
| 7 | Admin | Chennai |
| 8 | Ops | Hyderabad |

</div>
</div>

```sql
-- 4. skip AUTO_INCREMENT / DEFAULT columns
INSERT INTO employees (name, email, gender, salary, hire_date, dept_id)
VALUES ('Kavin', 'kavin@company.com', 'M', 65000, '2024-06-01', 1);
```

<div class="io">
<div>

**`employees` before**

| emp_id | name | email | gender | salary | hire_date | dept_id |
|---|---|---|---|---|---|---|
| 1 | Arun | arun@company.com | M | 90000 | 2019-03-10 | 1 |
| 2 | Priya | priya@company.com | F | 75000 | 2020-07-01 | 1 |
| 3 | Karthik | karthik@company.com | M | 60000 | 2021-01-15 | 1 |
| 4 | Divya | divya@company.com | F | 60000 | 2022-05-20 | 1 |
| 5 | Rahul | rahul@company.com | M | 80000 | 2018-11-05 | 2 |
| 6 | Sneha | sneha@company.com | F | 55000 | 2021-09-12 | 2 |
| 7 | Vijay | vijay@company.com | M | 45000 | 2023-02-01 | 2 |
| 8 | Meena | meena@company.com | F | 70000 | 2017-06-18 | 3 |
| 9 | Suresh | suresh@company.com | M | 40000 | 2023-08-08 | 3 |
| 10 | Anitha | anitha@company.com | F | 50000 | 2024-01-10 | NULL |

</div>
<div>

**`employees` after**

| emp_id | name | email | gender | salary | hire_date | dept_id |
|---|---|---|---|---|---|---|
| 1 | Arun | arun@company.com | M | 90000 | 2019-03-10 | 1 |
| 2 | Priya | priya@company.com | F | 75000 | 2020-07-01 | 1 |
| 3 | Karthik | karthik@company.com | M | 60000 | 2021-01-15 | 1 |
| 4 | Divya | divya@company.com | F | 60000 | 2022-05-20 | 1 |
| 5 | Rahul | rahul@company.com | M | 80000 | 2018-11-05 | 2 |
| 6 | Sneha | sneha@company.com | F | 55000 | 2021-09-12 | 2 |
| 7 | Vijay | vijay@company.com | M | 45000 | 2023-02-01 | 2 |
| 8 | Meena | meena@company.com | F | 70000 | 2017-06-18 | 3 |
| 9 | Suresh | suresh@company.com | M | 40000 | 2023-08-08 | 3 |
| 10 | Anitha | anitha@company.com | F | 50000 | 2024-01-10 | NULL |
| 11 | Kavin | kavin@company.com | M | 65000 | 2024-06-01 | 1 |

</div>
</div>

```sql
SELECT LAST_INSERT_ID();          -- id generated for Kavin
```

**Output**

| LAST_INSERT_ID() |
|---|
| 11 |

```sql
-- 5. copy rows from another query
INSERT INTO emp_backup SELECT * FROM employees WHERE dept_id = 1;
```

<div class="io">
<div>

**`emp_backup` before** (empty)

| emp_id | name | salary | dept_id |
|---|---|---|---|

</div>
<div>

**`emp_backup` after**

| emp_id | name | salary | dept_id |
|---|---|---|---|
| 1 | Arun | 90000 | 1 |
| 2 | Priya | 75000 | 1 |
| 3 | Karthik | 60000 | 1 |
| 4 | Divya | 60000 | 1 |
| 11 | Kavin | 65000 | 1 |

</div>
</div>

### Handle duplicates (MySQL specials)
```sql
INSERT IGNORE INTO departments VALUES (1, 'Engineering', 'Chennai');   -- skip silently if PK exists
```

**Result:** nothing changes in `departments`.

```sql
INSERT INTO departments (dept_id, dept_name, location) VALUES (1, 'Engineering', 'Coimbatore')
ON DUPLICATE KEY UPDATE location = VALUES(location);                   -- "upsert"
```

<div class="io">
<div>

**`departments` before**

| dept_id | dept_name | location |
|---|---|---|
| 1 | Engineering | Chennai |
| 2 | Sales | Mumbai |
| 3 | HR | Chennai |
| 4 | Support | Bangalore |

</div>
<div>

**`departments` after**

| dept_id | dept_name | location |
|---|---|---|
| 1 | Engineering | Coimbatore |
| 2 | Sales | Mumbai |
| 3 | HR | Chennai |
| 4 | Support | Bangalore |

</div>
</div>

```sql
REPLACE INTO departments VALUES (1, 'Engineering', 'Chennai');          -- delete old row + insert new
```

**Result:** nothing changes in `departments`.

## 2. UPDATE

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | salary | dept_id |
|---|---|---|---|
| 1 | Arun | 90000 | 1 |
| 2 | Priya | 75000 | 1 |
| 3 | Karthik | 60000 | 1 |
| 4 | Divya | 60000 | 1 |
| 5 | Rahul | 80000 | 2 |
| 6 | Sneha | 55000 | 2 |
| 7 | Vijay | 45000 | 2 |
| 8 | Meena | 70000 | 3 |
| 9 | Suresh | 40000 | 3 |
| 10 | Anitha | 50000 | NULL |

</div>
<div>

**Input: `departments`**

| dept_id | dept_name | location |
|---|---|---|
| 1 | Engineering | Chennai |
| 2 | Sales | Mumbai |
| 3 | HR | Chennai |
| 4 | Support | Bangalore |

</div>
</div>

```sql
UPDATE employees SET salary = 95000 WHERE emp_id = 1;
```

<div class="io">
<div>

**`employees` before**

| emp_id | name | salary |
|---|---|---|
| 1 | Arun | 90000 |

</div>
<div>

**`employees` after**

| emp_id | name | salary |
|---|---|---|
| 1 | Arun | 95000 |

</div>
</div>

Only the changed rows are shown; the other 9 stay the same.

```sql
-- many columns
UPDATE employees SET salary = 62000, dept_id = 2 WHERE emp_id = 3;
```

<div class="io">
<div>

**`employees` before**

| emp_id | name | salary | dept_id |
|---|---|---|---|
| 3 | Karthik | 60000 | 1 |

</div>
<div>

**`employees` after**

| emp_id | name | salary | dept_id |
|---|---|---|---|
| 3 | Karthik | 62000 | 2 |

</div>
</div>

Only the changed rows are shown; the other 9 stay the same.

```sql
-- calculation: 10% hike for Sales
UPDATE employees SET salary = salary * 1.10 WHERE dept_id = 2;
```

<div class="io">
<div>

**`employees` before**

| emp_id | name | salary | dept_id |
|---|---|---|---|
| 5 | Rahul | 80000 | 2 |
| 6 | Sneha | 55000 | 2 |
| 7 | Vijay | 45000 | 2 |

</div>
<div>

**`employees` after**

| emp_id | name | salary | dept_id |
|---|---|---|---|
| 5 | Rahul | 88000 | 2 |
| 6 | Sneha | 60500 | 2 |
| 7 | Vijay | 49500 | 2 |

</div>
</div>

Only the changed rows are shown; the other 7 stay the same.

```sql
-- with CASE: different hike per department
UPDATE employees
SET salary = CASE
                WHEN dept_id = 1 THEN salary * 1.10
                WHEN dept_id = 2 THEN salary * 1.05
                ELSE salary
             END;
```

<div class="io">
<div>

**`employees` before**

| emp_id | name | salary | dept_id |
|---|---|---|---|
| 1 | Arun | 90000 | 1 |
| 2 | Priya | 75000 | 1 |
| 3 | Karthik | 60000 | 1 |
| 4 | Divya | 60000 | 1 |
| 5 | Rahul | 80000 | 2 |
| 6 | Sneha | 55000 | 2 |
| 7 | Vijay | 45000 | 2 |

</div>
<div>

**`employees` after**

| emp_id | name | salary | dept_id |
|---|---|---|---|
| 1 | Arun | 99000 | 1 |
| 2 | Priya | 82500 | 1 |
| 3 | Karthik | 66000 | 1 |
| 4 | Divya | 66000 | 1 |
| 5 | Rahul | 84000 | 2 |
| 6 | Sneha | 57750 | 2 |
| 7 | Vijay | 47250 | 2 |

</div>
</div>

Only the changed rows are shown; the other 3 stay the same.

```sql
-- update using another table (JOIN)
UPDATE employees e
JOIN departments d ON e.dept_id = d.dept_id
SET e.salary = e.salary + 5000
WHERE d.location = 'Chennai';
```

<div class="io">
<div>

**`employees` before**

| emp_id | name | salary | dept_id |
|---|---|---|---|
| 1 | Arun | 90000 | 1 |
| 2 | Priya | 75000 | 1 |
| 3 | Karthik | 60000 | 1 |
| 4 | Divya | 60000 | 1 |
| 8 | Meena | 70000 | 3 |
| 9 | Suresh | 40000 | 3 |

</div>
<div>

**`employees` after**

| emp_id | name | salary | dept_id |
|---|---|---|---|
| 1 | Arun | 95000 | 1 |
| 2 | Priya | 80000 | 1 |
| 3 | Karthik | 65000 | 1 |
| 4 | Divya | 65000 | 1 |
| 8 | Meena | 75000 | 3 |
| 9 | Suresh | 45000 | 3 |

</div>
</div>

Only the changed rows are shown; the other 4 stay the same.

> ⚠️ **UPDATE without WHERE changes every row.** MySQL Workbench has "safe update mode"
> (`SET SQL_SAFE_UPDATES = 1;`) which blocks UPDATE/DELETE without a key in WHERE.

## 3. DELETE

```sql
DELETE FROM employees WHERE emp_id = 10;
```

<div class="io">
<div>

**`employees` before**

| emp_id | name |
|---|---|
| 1 | Arun |
| 2 | Priya |
| 3 | Karthik |
| 4 | Divya |
| 5 | Rahul |
| 6 | Sneha |
| 7 | Vijay |
| 8 | Meena |
| 9 | Suresh |
| 10 | Anitha |

</div>
<div>

**`employees` after**

| emp_id | name |
|---|---|
| 1 | Arun |
| 2 | Priya |
| 3 | Karthik |
| 4 | Divya |
| 5 | Rahul |
| 6 | Sneha |
| 7 | Vijay |
| 8 | Meena |
| 9 | Suresh |

</div>
</div>

```sql
DELETE FROM employees WHERE salary < 45000;
```

<div class="io">
<div>

**`employees` before**

| emp_id | name | salary |
|---|---|---|
| 1 | Arun | 90000 |
| 2 | Priya | 75000 |
| 3 | Karthik | 60000 |
| 4 | Divya | 60000 |
| 5 | Rahul | 80000 |
| 6 | Sneha | 55000 |
| 7 | Vijay | 45000 |
| 8 | Meena | 70000 |
| 9 | Suresh | 40000 |
| 10 | Anitha | 50000 |

</div>
<div>

**`employees` after**

| emp_id | name | salary |
|---|---|---|
| 1 | Arun | 90000 |
| 2 | Priya | 75000 |
| 3 | Karthik | 60000 |
| 4 | Divya | 60000 |
| 5 | Rahul | 80000 |
| 6 | Sneha | 55000 |
| 7 | Vijay | 45000 |
| 8 | Meena | 70000 |
| 10 | Anitha | 50000 |

</div>
</div>

A parent row that other rows still point to cannot be deleted. Arun is a manager and is on a project:
```sql
DELETE FROM employees WHERE emp_id = 1;
```

**Output**

```text
ERROR 1451 (23000): Cannot delete or update a parent row: a foreign key constraint fails (`company`.`employees`, CONSTRAINT `employees_ibfk_2` FOREIGN KEY (`manager_id`) REFERENCES `employees` (`emp_id`))
```

The next examples delete such rows too, so they use a copy of the table that has no foreign keys:
`CREATE TABLE emp_copy AS SELECT * FROM employees;`
```sql
DELETE FROM emp_copy;                          -- ALL rows (structure stays)
```

<div class="io">
<div>

**`emp_copy` before**

| emp_id | name |
|---|---|
| 1 | Arun |
| 2 | Priya |
| 3 | Karthik |
| 4 | Divya |
| 5 | Rahul |
| 6 | Sneha |
| 7 | Vijay |
| 8 | Meena |
| 9 | Suresh |
| 10 | Anitha |

</div>
<div>

**`emp_copy` after** (empty)

| emp_id | name |
|---|---|

</div>
</div>

```sql
-- delete using a join
DELETE e FROM emp_copy e
JOIN departments d ON e.dept_id = d.dept_id
WHERE d.dept_name = 'HR';
```

<div class="io">
<div>

**`emp_copy` before**

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 1 |
| 5 | Rahul | 2 |
| 6 | Sneha | 2 |
| 7 | Vijay | 2 |
| 8 | Meena | 3 |
| 9 | Suresh | 3 |
| 10 | Anitha | NULL |

</div>
<div>

**`emp_copy` after**

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 1 |
| 5 | Rahul | 2 |
| 6 | Sneha | 2 |
| 7 | Vijay | 2 |
| 10 | Anitha | NULL |

</div>
</div>

```sql
-- delete with limit
DELETE FROM emp_copy ORDER BY hire_date LIMIT 1;   -- oldest hire
```

<div class="io">
<div>

**`emp_copy` before**

| emp_id | name | hire_date |
|---|---|---|
| 1 | Arun | 2019-03-10 |
| 2 | Priya | 2020-07-01 |
| 3 | Karthik | 2021-01-15 |
| 4 | Divya | 2022-05-20 |
| 5 | Rahul | 2018-11-05 |
| 6 | Sneha | 2021-09-12 |
| 7 | Vijay | 2023-02-01 |
| 8 | Meena | 2017-06-18 |
| 9 | Suresh | 2023-08-08 |
| 10 | Anitha | 2024-01-10 |

</div>
<div>

**`emp_copy` after**

| emp_id | name | hire_date |
|---|---|---|
| 1 | Arun | 2019-03-10 |
| 2 | Priya | 2020-07-01 |
| 3 | Karthik | 2021-01-15 |
| 4 | Divya | 2022-05-20 |
| 5 | Rahul | 2018-11-05 |
| 6 | Sneha | 2021-09-12 |
| 7 | Vijay | 2023-02-01 |
| 9 | Suresh | 2023-08-08 |
| 10 | Anitha | 2024-01-10 |

</div>
</div>

Remember: you cannot delete a parent row that a child FK still points to (unless `ON DELETE CASCADE`).

## 4. Safe habit before any UPDATE/DELETE

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 1 | Arun | arun@company.com | M | 90000 | 2019-03-10 | 1 | NULL |
| 2 | Priya | priya@company.com | F | 75000 | 2020-07-01 | 1 | 1 |
| 3 | Karthik | karthik@company.com | M | 60000 | 2021-01-15 | 1 | 1 |
| 4 | Divya | divya@company.com | F | 60000 | 2022-05-20 | 1 | 2 |
| 5 | Rahul | rahul@company.com | M | 80000 | 2018-11-05 | 2 | NULL |
| 6 | Sneha | sneha@company.com | F | 55000 | 2021-09-12 | 2 | 5 |
| 7 | Vijay | vijay@company.com | M | 45000 | 2023-02-01 | 2 | 5 |
| 8 | Meena | meena@company.com | F | 70000 | 2017-06-18 | 3 | NULL |
| 9 | Suresh | suresh@company.com | M | 40000 | 2023-08-08 | 3 | 8 |
| 10 | Anitha | anitha@company.com | F | 50000 | 2024-01-10 | NULL | NULL |

</div>
</div>

```sql
-- Step 1: run SELECT with the same WHERE to see what will change
SELECT * FROM employees WHERE dept_id = 2;
```

**Output** – 3 rows

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 5 | Rahul | rahul@company.com | M | 80000 | 2018-11-05 | 2 | NULL |
| 6 | Sneha | sneha@company.com | F | 55000 | 2021-09-12 | 2 | 5 |
| 7 | Vijay | vijay@company.com | M | 45000 | 2023-02-01 | 2 | 5 |

```sql
-- Step 2: wrap in a transaction
START TRANSACTION;
UPDATE employees SET salary = salary * 1.1 WHERE dept_id = 2;
```

<div class="io">
<div>

**`employees` before**

| emp_id | name | salary | dept_id |
|---|---|---|---|
| 5 | Rahul | 80000 | 2 |
| 6 | Sneha | 55000 | 2 |
| 7 | Vijay | 45000 | 2 |

</div>
<div>

**`employees` after**

| emp_id | name | salary | dept_id |
|---|---|---|---|
| 5 | Rahul | 88000 | 2 |
| 6 | Sneha | 60500 | 2 |
| 7 | Vijay | 49500 | 2 |

</div>
</div>

Only the changed rows are shown; the other 7 stay the same.

```sql
SELECT * FROM employees WHERE dept_id = 2;    -- check
```

**Output** – 3 rows

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 5 | Rahul | rahul@company.com | M | 88000 | 2018-11-05 | 2 | NULL |
| 6 | Sneha | sneha@company.com | F | 60500 | 2021-09-12 | 2 | 5 |
| 7 | Vijay | vijay@company.com | M | 49500 | 2023-02-01 | 2 | 5 |

```sql
ROLLBACK;   -- or COMMIT if correct
SELECT name, salary FROM employees WHERE dept_id = 2;   -- after ROLLBACK the old salaries are back
```

**Output** – 3 rows

| name | salary |
|---|---|
| Rahul | 80000 |
| Sneha | 55000 |
| Vijay | 45000 |

## Practice

<div class="io">
<div>

**Input: `projects`**

| project_id | project_name | budget | dept_id |
|---|---|---|---|
| 101 | CRM Revamp | 500000 | 1 |
| 102 | Mobile App | 300000 | 1 |
| 103 | Sales Portal | 200000 | 2 |
| 104 | Hiring Tool | 100000 | 3 |
| 105 | Chatbot | 150000 | 4 |

</div>
<div>

**Input: `employees`**

| emp_id | name | salary | dept_id |
|---|---|---|---|
| 1 | Arun | 90000 | 1 |
| 2 | Priya | 75000 | 1 |
| 3 | Karthik | 60000 | 1 |
| 4 | Divya | 60000 | 1 |
| 5 | Rahul | 80000 | 2 |
| 6 | Sneha | 55000 | 2 |
| 7 | Vijay | 45000 | 2 |
| 8 | Meena | 70000 | 3 |
| 9 | Suresh | 40000 | 3 |
| 10 | Anitha | 50000 | NULL |

</div>
<div>

**Input: `emp_projects`**

| emp_id | project_id | role |
|---|---|---|
| 1 | 101 | Lead |
| 2 | 101 | Developer |
| 2 | 102 | Developer |
| 3 | 102 | Developer |
| 4 | 102 | Tester |
| 5 | 103 | Lead |
| 6 | 103 | Analyst |
| 8 | 104 | Lead |

</div>
<div>

**Input: `departments`**

| dept_id | dept_name | location |
|---|---|---|
| 1 | Engineering | Chennai |
| 2 | Sales | Mumbai |
| 3 | HR | Chennai |
| 4 | Support | Bangalore |

</div>
</div>

1. Insert a project 106 'Analytics', budget 250000, dept 1.
   ```sql
   INSERT INTO projects VALUES (106, 'Analytics', 250000, 1);
   ```

   **`projects` before**

   | project_id | project_name | budget | dept_id |
   |---|---|---|---|
   | 101 | CRM Revamp | 500000 | 1 |
   | 102 | Mobile App | 300000 | 1 |
   | 103 | Sales Portal | 200000 | 2 |
   | 104 | Hiring Tool | 100000 | 3 |
   | 105 | Chatbot | 150000 | 4 |

   **`projects` after**

   | project_id | project_name | budget | dept_id |
   |---|---|---|---|
   | 101 | CRM Revamp | 500000 | 1 |
   | 102 | Mobile App | 300000 | 1 |
   | 103 | Sales Portal | 200000 | 2 |
   | 104 | Hiring Tool | 100000 | 3 |
   | 105 | Chatbot | 150000 | 4 |
   | 106 | Analytics | 250000 | 1 |

2. Give Vijay (emp 7) a 15% raise.
   ```sql
   UPDATE employees SET salary = salary * 1.15 WHERE emp_id = 7;
   ```

   **`employees` before**

   | emp_id | name | salary |
   |---|---|---|
   | 7 | Vijay | 45000 |

   **`employees` after**

   | emp_id | name | salary |
   |---|---|---|
   | 7 | Vijay | 51750 |

   Only the changed rows are shown; the other 9 stay the same.

3. Move Anitha into Support.
   ```sql
   UPDATE employees SET dept_id = 4 WHERE name = 'Anitha';
   ```

   **`employees` before**

   | emp_id | name | dept_id |
   |---|---|---|
   | 10 | Anitha | NULL |

   **`employees` after**

   | emp_id | name | dept_id |
   |---|---|---|
   | 10 | Anitha | 4 |

   Only the changed rows are shown; the other 9 stay the same.

4. Delete all project assignments with role 'Tester'.
   ```sql
   DELETE FROM emp_projects WHERE role = 'Tester';
   ```

   **`emp_projects` before**

   | emp_id | project_id | role |
   |---|---|---|
   | 1 | 101 | Lead |
   | 2 | 101 | Developer |
   | 2 | 102 | Developer |
   | 3 | 102 | Developer |
   | 4 | 102 | Tester |
   | 5 | 103 | Lead |
   | 6 | 103 | Analyst |
   | 8 | 104 | Lead |

   **`emp_projects` after**

   | emp_id | project_id | role |
   |---|---|---|
   | 1 | 101 | Lead |
   | 2 | 101 | Developer |
   | 2 | 102 | Developer |
   | 3 | 102 | Developer |
   | 5 | 103 | Lead |
   | 6 | 103 | Analyst |
   | 8 | 104 | Lead |

5. Increase budget by 10% for projects of departments in Chennai.
   ```sql
   UPDATE projects p JOIN departments d ON p.dept_id = d.dept_id
   SET p.budget = p.budget * 1.10
   WHERE d.location = 'Chennai';
   ```

   **`projects` before**

   | project_id | project_name | budget | dept_id |
   |---|---|---|---|
   | 101 | CRM Revamp | 500000 | 1 |
   | 102 | Mobile App | 300000 | 1 |
   | 103 | Sales Portal | 200000 | 2 |
   | 104 | Hiring Tool | 100000 | 3 |
   | 105 | Chatbot | 150000 | 4 |

   **`projects` after**

   | project_id | project_name | budget | dept_id |
   |---|---|---|---|
   | 101 | CRM Revamp | 550000 | 1 |
   | 102 | Mobile App | 330000 | 1 |
   | 103 | Sales Portal | 200000 | 2 |
   | 104 | Hiring Tool | 110000 | 3 |
   | 105 | Chatbot | 150000 | 4 |
