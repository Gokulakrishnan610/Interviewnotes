# 20 – Classic SQL Interview Queries

These come up again and again. Learn **2–3 ways** for each.

## 1. Second highest salary

<div class="io">
<div>

**Input: `employees`**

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
</div>

```sql
-- Way 1: subquery
SELECT MAX(salary) FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```

**Output**

| MAX(salary) |
|---|
| 80000 |

```sql
-- Way 2: LIMIT/OFFSET on distinct values
SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 1;
```

**Output**

| salary |
|---|
| 80000 |

```sql
-- Way 3: DENSE_RANK
SELECT salary FROM (
    SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS r FROM employees
) t WHERE r = 2 LIMIT 1;
```

**Output**

| salary |
|---|
| 80000 |

Answer: **80000**. Return NULL (not empty) when there is no 2nd: Way 1 does that automatically.

## 2. Nth highest salary (general)

<div class="io">
<div>

**Input: `employees`**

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
</div>

```sql
-- N = 4
SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 3;
```

**Output**

| salary |
|---|
| 70000 |

```sql
-- correlated version (works everywhere): count how many distinct salaries are greater
SELECT DISTINCT salary FROM employees e1
WHERE 3 = (SELECT COUNT(DISTINCT salary) FROM employees e2 WHERE e2.salary > e1.salary);   -- N-1 = 3
```

**Output**

| salary |
|---|
| 70000 |

As a function:
```sql
DELIMITER $$
CREATE FUNCTION nth_salary(n INT) RETURNS DECIMAL(10,2) DETERMINISTIC
BEGIN
    DECLARE m INT DEFAULT n - 1;
    RETURN (SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET m);
END $$
DELIMITER ;

SELECT nth_salary(4);
```

**Output**

| nth_salary(4) |
|---|
| 70000 |

## 3. Highest salary in each department (with name)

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
</div>

```sql
SELECT e.name, e.dept_id, e.salary
FROM employees e
JOIN (SELECT dept_id, MAX(salary) AS mx FROM employees GROUP BY dept_id) m
  ON e.dept_id = m.dept_id AND e.salary = m.mx;
```

**Output** – 3 rows

| name | dept_id | salary |
|---|---|---|
| Arun | 1 | 90000 |
| Rahul | 2 | 80000 |
| Meena | 3 | 70000 |

## 4. Top N per group – top 2 salaries per department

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
</div>

```sql
WITH ranked AS (
    SELECT name, dept_id, salary,
           DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS r
    FROM employees
)
SELECT * FROM ranked WHERE r <= 2;
```

**Output** – 7 rows

| name | dept_id | salary | r |
|---|---|---|---|
| Anitha | NULL | 50000 | 1 |
| Arun | 1 | 90000 | 1 |
| Priya | 1 | 75000 | 2 |
| Rahul | 2 | 80000 | 1 |
| Sneha | 2 | 55000 | 2 |
| Meena | 3 | 70000 | 1 |
| Suresh | 3 | 40000 | 2 |

## 5. Find duplicate rows

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | email | salary |
|---|---|---|---|
| 1 | Arun | arun@company.com | 90000 |
| 2 | Priya | priya@company.com | 75000 |
| 3 | Karthik | karthik@company.com | 60000 |
| 4 | Divya | divya@company.com | 60000 |
| 5 | Rahul | rahul@company.com | 80000 |
| 6 | Sneha | sneha@company.com | 55000 |
| 7 | Vijay | vijay@company.com | 45000 |
| 8 | Meena | meena@company.com | 70000 |
| 9 | Suresh | suresh@company.com | 40000 |
| 10 | Anitha | anitha@company.com | 50000 |

</div>
<div>

**Input: `customers`**

| id | name | email |
|---|---|---|
| 1 | Ravi | ravi@mail.com |
| 2 | Latha | latha@mail.com |
| 3 | Ravi | ravi@mail.com |
| 4 | Mani | mani@mail.com |
| 5 | Ravi | ravi@mail.com |

</div>
</div>

```sql
-- duplicate salaries
SELECT salary, COUNT(*) FROM employees GROUP BY salary HAVING COUNT(*) > 1;
```

**Output**

| salary | COUNT(\*) |
|---|---|
| 60000 | 2 |

```sql
-- duplicate on multiple columns
SELECT name, email, COUNT(*) FROM customers GROUP BY name, email HAVING COUNT(*) > 1;
```

**Output**

| name | email | COUNT(\*) |
|---|---|---|
| Ravi | ravi@mail.com | 3 |

## 6. Delete duplicates, keep one (lowest id)

<div class="io">
<div>

**Input: `customers`**

| id | name | email |
|---|---|---|
| 1 | Ravi | ravi@mail.com |
| 2 | Latha | latha@mail.com |
| 3 | Ravi | ravi@mail.com |
| 4 | Mani | mani@mail.com |
| 5 | Ravi | ravi@mail.com |

</div>
</div>

```sql
-- Way 1: self join
DELETE c1 FROM customers c1
JOIN customers c2
  ON c1.email = c2.email AND c1.id > c2.id;
```

<div class="io">
<div>

**`customers` before**

| id | name | email |
|---|---|---|
| 1 | Ravi | ravi@mail.com |
| 2 | Latha | latha@mail.com |
| 3 | Ravi | ravi@mail.com |
| 4 | Mani | mani@mail.com |
| 5 | Ravi | ravi@mail.com |

</div>
<div>

**`customers` after**

| id | name | email |
|---|---|---|
| 1 | Ravi | ravi@mail.com |
| 2 | Latha | latha@mail.com |
| 4 | Mani | mani@mail.com |

</div>
</div>

```sql
-- Way 2: ROW_NUMBER
DELETE FROM customers WHERE id IN (
    SELECT id FROM (
        SELECT id, ROW_NUMBER() OVER (PARTITION BY email ORDER BY id) AS rn
        FROM customers
    ) t WHERE rn > 1
);
```

<div class="io">
<div>

**`customers` before**

| id | name | email |
|---|---|---|
| 1 | Ravi | ravi@mail.com |
| 2 | Latha | latha@mail.com |
| 3 | Ravi | ravi@mail.com |
| 4 | Mani | mani@mail.com |
| 5 | Ravi | ravi@mail.com |

</div>
<div>

**`customers` after**

| id | name | email |
|---|---|---|
| 1 | Ravi | ravi@mail.com |
| 2 | Latha | latha@mail.com |
| 4 | Mani | mani@mail.com |

</div>
</div>

(The extra wrapper `SELECT id FROM (...) t` is needed in MySQL because you cannot select from the table you delete from directly.)

## 7. Employees earning more than their manager

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | salary | manager_id |
|---|---|---|---|
| 1 | Arun | 90000 | NULL |
| 2 | Priya | 75000 | 1 |
| 3 | Karthik | 60000 | 1 |
| 4 | Divya | 60000 | 2 |
| 5 | Rahul | 80000 | NULL |
| 6 | Sneha | 55000 | 5 |
| 7 | Vijay | 45000 | 5 |
| 8 | Meena | 70000 | NULL |
| 9 | Suresh | 40000 | 8 |
| 10 | Anitha | 50000 | NULL |

</div>
</div>

```sql
SELECT e.name FROM employees e
JOIN employees m ON e.manager_id = m.emp_id
WHERE e.salary > m.salary;
```

**Output:** no rows (nothing matches).

## 8. Departments with no employees / rows with no match

<div class="io">
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
<div>

**Input: `employees`**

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
</div>

```sql
SELECT d.dept_name FROM departments d
LEFT JOIN employees e ON e.dept_id = d.dept_id
WHERE e.emp_id IS NULL;
```

**Output**

| dept_name |
|---|
| Support |

## 9. Count employees per department including zero

<div class="io">
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
<div>

**Input: `employees`**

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
</div>

```sql
SELECT d.dept_name, COUNT(e.emp_id) FROM departments d
LEFT JOIN employees e ON e.dept_id = d.dept_id GROUP BY d.dept_name;
```

**Output** – 4 rows

| dept_name | COUNT(e.emp_id) |
|---|---|
| Engineering | 4 |
| HR | 2 |
| Sales | 3 |
| Support | 0 |

## 10. Odd / even rows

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
SELECT * FROM employees WHERE MOD(emp_id, 2) = 1;            -- by id
```

**Output** – 5 rows

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 1 | Arun | arun@company.com | M | 90000 | 2019-03-10 | 1 | NULL |
| 3 | Karthik | karthik@company.com | M | 60000 | 2021-01-15 | 1 | 1 |
| 5 | Rahul | rahul@company.com | M | 80000 | 2018-11-05 | 2 | NULL |
| 7 | Vijay | vijay@company.com | M | 45000 | 2023-02-01 | 2 | 5 |
| 9 | Suresh | suresh@company.com | M | 40000 | 2023-08-08 | 3 | 8 |

```sql
SELECT * FROM (SELECT e.*, ROW_NUMBER() OVER (ORDER BY emp_id) rn FROM employees e) t
WHERE rn % 2 = 0;                                            -- by position
```

**Output** – 5 rows

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id | rn |
|---|---|---|---|---|---|---|---|---|
| 2 | Priya | priya@company.com | F | 75000 | 2020-07-01 | 1 | 1 | 2 |
| 4 | Divya | divya@company.com | F | 60000 | 2022-05-20 | 1 | 2 | 4 |
| 6 | Sneha | sneha@company.com | F | 55000 | 2021-09-12 | 2 | 5 | 6 |
| 8 | Meena | meena@company.com | F | 70000 | 2017-06-18 | 3 | NULL | 8 |
| 10 | Anitha | anitha@company.com | F | 50000 | 2024-01-10 | NULL | NULL | 10 |

## 11. First and last record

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
SELECT * FROM employees ORDER BY emp_id LIMIT 1;
```

**Output**

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 1 | Arun | arun@company.com | M | 90000 | 2019-03-10 | 1 | NULL |

```sql
SELECT * FROM employees ORDER BY emp_id DESC LIMIT 1;
```

**Output**

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 10 | Anitha | anitha@company.com | F | 50000 | 2024-01-10 | NULL | NULL |

## 12. Last 3 records in original order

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
SELECT * FROM (SELECT * FROM employees ORDER BY emp_id DESC LIMIT 3) t ORDER BY emp_id;
```

**Output** – 3 rows

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 8 | Meena | meena@company.com | F | 70000 | 2017-06-18 | 3 | NULL |
| 9 | Suresh | suresh@company.com | M | 40000 | 2023-08-08 | 3 | 8 |
| 10 | Anitha | anitha@company.com | F | 50000 | 2024-01-10 | NULL | NULL |

## 13. Swap values (M ↔ F) in one UPDATE

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | gender |
|---|---|---|
| 1 | Arun | M |
| 2 | Priya | F |
| 3 | Karthik | M |
| 4 | Divya | F |
| 5 | Rahul | M |
| 6 | Sneha | F |
| 7 | Vijay | M |
| 8 | Meena | F |
| 9 | Suresh | M |
| 10 | Anitha | F |

</div>
</div>

```sql
UPDATE employees SET gender = CASE gender WHEN 'M' THEN 'F' WHEN 'F' THEN 'M' END;
```

<div class="io">
<div>

**`employees` before**

| emp_id | name | gender |
|---|---|---|
| 1 | Arun | M |
| 2 | Priya | F |
| 3 | Karthik | M |
| 4 | Divya | F |
| 5 | Rahul | M |
| 6 | Sneha | F |
| 7 | Vijay | M |
| 8 | Meena | F |
| 9 | Suresh | M |
| 10 | Anitha | F |

</div>
<div>

**`employees` after**

| emp_id | name | gender |
|---|---|---|
| 1 | Arun | F |
| 2 | Priya | M |
| 3 | Karthik | F |
| 4 | Divya | M |
| 5 | Rahul | F |
| 6 | Sneha | M |
| 7 | Vijay | F |
| 8 | Meena | M |
| 9 | Suresh | F |
| 10 | Anitha | M |

</div>
</div>

## 14. Copy table structure only / with data
```sql
CREATE TABLE emp2 LIKE employees;                       -- structure + indexes
CREATE TABLE emp3 AS SELECT * FROM employees;           -- structure + data
CREATE TABLE emp4 AS SELECT * FROM employees WHERE 1 = 0;   -- structure only
```

## 15. Cumulative / running sum

<div class="io">
<div>

**Input: `employees`**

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
</div>

```sql
SELECT name, salary, SUM(salary) OVER (ORDER BY emp_id) AS running FROM employees;
```

**Output** – 10 rows

| name | salary | running |
|---|---|---|
| Arun | 90000 | 90000 |
| Priya | 75000 | 165000 |
| Karthik | 60000 | 225000 |
| Divya | 60000 | 285000 |
| Rahul | 80000 | 365000 |
| Sneha | 55000 | 420000 |
| Vijay | 45000 | 465000 |
| Meena | 70000 | 535000 |
| Suresh | 40000 | 575000 |
| Anitha | 50000 | 625000 |

```sql
-- without window functions:
SELECT e1.emp_id, e1.salary,
       (SELECT SUM(e2.salary) FROM employees e2 WHERE e2.emp_id <= e1.emp_id) AS running
FROM employees e1;
```

**Output** – 10 rows

| emp_id | salary | running |
|---|---|---|
| 1 | 90000 | 90000 |
| 2 | 75000 | 165000 |
| 3 | 60000 | 225000 |
| 4 | 60000 | 285000 |
| 5 | 80000 | 365000 |
| 6 | 55000 | 420000 |
| 7 | 45000 | 465000 |
| 8 | 70000 | 535000 |
| 9 | 40000 | 575000 |
| 10 | 50000 | 625000 |

## 16. Consecutive values – e.g. a number appearing 3 times in a row

<div class="io">
<div>

**Input: `logs`**

| id | num |
|---|---|
| 1 | 1 |
| 2 | 1 |
| 3 | 1 |
| 4 | 2 |
| 5 | 1 |
| 6 | 2 |
| 7 | 2 |

</div>
</div>

Table `logs(id, num)`:
```sql
SELECT DISTINCT l1.num
FROM logs l1
JOIN logs l2 ON l2.id = l1.id + 1 AND l2.num = l1.num
JOIN logs l3 ON l3.id = l1.id + 2 AND l3.num = l1.num;
```

**Output**

| num |
|---|
| 1 |

```sql
-- with window functions
SELECT DISTINCT num FROM (
    SELECT num, LAG(num, 1) OVER (ORDER BY id) p1, LAG(num, 2) OVER (ORDER BY id) p2 FROM logs
) t WHERE num = p1 AND num = p2;
```

**Output**

| num |
|---|
| 1 |

## 17. Day-over-day change (e.g. temperature higher than yesterday)

<div class="io">
<div>

**Input: `weather`**

| id | record_date | temp |
|---|---|---|
| 1 | 2024-01-01 | 30 |
| 2 | 2024-01-02 | 34 |
| 3 | 2024-01-03 | 31 |
| 4 | 2024-01-04 | 33 |

</div>
</div>

Table `weather(id, record_date, temp)`:
```sql
SELECT w1.id FROM weather w1
JOIN weather w2 ON w1.record_date = DATE_ADD(w2.record_date, INTERVAL 1 DAY)
WHERE w1.temp > w2.temp;
```

**Output** – 2 rows

| id |
|---|
| 2 |
| 4 |

## 18. Customers who never ordered

<div class="io">
<div>

**Input: `customers`**

| customer_id | name |
|---|---|
| 1 | Ravi |
| 2 | Latha |
| 3 | Mani |

</div>
<div>

**Input: `orders`**

| order_id | customer_id | product_id |
|---|---|---|
| 11 | 1 | 1 |
| 12 | 1 | 2 |
| 13 | 3 | 1 |

</div>
</div>

```sql
SELECT c.name FROM customers c
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id);
```

**Output**

| name |
|---|
| Latha |

## 19. Customers who bought ALL products (relational division)

<div class="io">
<div>

**Input: `orders`**

| order_id | customer_id | product_id |
|---|---|---|
| 11 | 1 | 1 |
| 12 | 1 | 2 |
| 13 | 3 | 1 |
| 14 | 3 | 1 |

</div>
<div>

**Input: `products`**

| product_id | product_name |
|---|---|
| 1 | Pen |
| 2 | Book |

</div>
</div>

```sql
SELECT customer_id FROM orders
GROUP BY customer_id
HAVING COUNT(DISTINCT product_id) = (SELECT COUNT(*) FROM products);
```

**Output**

| customer_id |
|---|
| 1 |

## 20. Month-wise total and month-over-month growth

<div class="io">
<div>

**Input: `orders`**

| order_id | order_date | amount |
|---|---|---|
| 1 | 2024-01-05 | 1000 |
| 2 | 2024-01-20 | 1000 |
| 3 | 2024-02-10 | 3000 |
| 4 | 2024-03-02 | 1500 |
| 5 | 2024-03-25 | 900 |

</div>
</div>

Table `orders(order_id, order_date, amount)`:
```sql
WITH monthly AS (
    SELECT DATE_FORMAT(order_date, '%Y-%m') AS mon, SUM(amount) AS total
    FROM orders GROUP BY mon
)
SELECT mon, total,
       total - LAG(total) OVER (ORDER BY mon) AS change_amt,
       ROUND(100 * (total - LAG(total) OVER (ORDER BY mon)) / LAG(total) OVER (ORDER BY mon), 2) AS growth_pct
FROM monthly;
```

**Output** – 3 rows

| mon | total | change_amt | growth_pct |
|---|---|---|---|
| 2024-01 | 2000 | NULL | NULL |
| 2024-02 | 3000 | 1000 | 50 |
| 2024-03 | 2400 | -600 | -20 |

## 21. Median salary

<div class="io">
<div>

**Input: `employees`**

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
</div>

```sql
SELECT AVG(salary) AS median FROM (
    SELECT salary,
           ROW_NUMBER() OVER (ORDER BY salary) AS rn,
           COUNT(*) OVER () AS cnt
    FROM employees
) t
WHERE rn IN (FLOOR((cnt + 1) / 2), CEIL((cnt + 1) / 2));
-- 10 rows → avg of 5th and 6th = (60000 + 60000)/2 = 60000
```

**Output**

| median |
|---|
| 60000 |

## 22. Find gaps in an id sequence

<div class="io">
<div>

**Input: `employees`**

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
</div>

```sql
SELECT a.emp_id + 1 AS missing_from
FROM employees a
LEFT JOIN employees b ON b.emp_id = a.emp_id + 1
WHERE b.emp_id IS NULL AND a.emp_id < (SELECT MAX(emp_id) FROM employees);
```

**Output:** no rows (nothing matches).

## 23. Employees who joined in the same month as their manager

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | hire_date | manager_id |
|---|---|---|---|
| 1 | Arun | 2019-03-10 | NULL |
| 2 | Priya | 2020-07-01 | 1 |
| 3 | Karthik | 2021-01-15 | 1 |
| 4 | Divya | 2022-05-20 | 2 |
| 5 | Rahul | 2018-11-05 | NULL |
| 6 | Sneha | 2021-09-12 | 5 |
| 7 | Vijay | 2023-02-01 | 5 |
| 8 | Meena | 2017-06-18 | NULL |
| 9 | Suresh | 2023-08-08 | 8 |
| 10 | Anitha | 2024-01-10 | NULL |

</div>
</div>

```sql
SELECT e.name FROM employees e JOIN employees m ON e.manager_id = m.emp_id
WHERE MONTH(e.hire_date) = MONTH(m.hire_date);
```

**Output:** no rows (nothing matches).

## 24. Show employees and total count on every row

<div class="io">
<div>

**Input: `employees`**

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
</div>

```sql
SELECT name, COUNT(*) OVER () AS total_employees FROM employees;
```

**Output** – 10 rows

| name | total_employees |
|---|---|
| Arun | 10 |
| Priya | 10 |
| Karthik | 10 |
| Divya | 10 |
| Rahul | 10 |
| Sneha | 10 |
| Vijay | 10 |
| Meena | 10 |
| Suresh | 10 |
| Anitha | 10 |

## 25. Get the department with max employees (handle ties)

<div class="io">
<div>

**Input: `employees`**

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
</div>

```sql
SELECT dept_id, COUNT(*) AS c FROM employees GROUP BY dept_id
HAVING COUNT(*) = (SELECT MAX(c2) FROM (SELECT COUNT(*) c2 FROM employees GROUP BY dept_id) t);
```

**Output**

| dept_id | c |
|---|---|
| 1 | 4 |

## Common mistakes interviewers look for
| Mistake | Fix |
|---|---|
| `= NULL` | `IS NULL` |
| `NOT IN` with NULLs in subquery | `NOT EXISTS` |
| `COUNT(*)` in LEFT JOIN gives 1 for empty groups | `COUNT(child.id)` |
| Non-aggregated column in SELECT with GROUP BY | add it to GROUP BY or aggregate it |
| Filtering right table of a LEFT JOIN in WHERE | move condition into ON |
| Alias used in WHERE | repeat expression or use subquery |
| `LIMIT` without `ORDER BY` | always add ORDER BY – otherwise order is random |
| Second highest using `LIMIT 1,1` without DISTINCT | ties break it – use DISTINCT or DENSE_RANK |
