# 11 – Subqueries and CTEs

A **subquery** is a query inside another query, written in brackets `( )`.
It can appear in `WHERE`, `FROM`, `SELECT` or `HAVING`.

```mermaid
flowchart TD
    S[Subquery types] --> A[Single-row<br/>returns 1 value<br/>use = > <]
    S --> B[Multi-row<br/>returns a list<br/>use IN ANY ALL]
    S --> C[Correlated<br/>uses outer row<br/>runs once per outer row]
    S --> D[Derived table<br/>subquery in FROM]
    S --> E[Scalar subquery<br/>in SELECT list]
```

## 1. Single-row subquery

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
-- employees earning more than the average (62500)
SELECT name, salary FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
```

**Output** – 4 rows

| name | salary |
|---|---|
| Arun | 90000 |
| Priya | 75000 |
| Rahul | 80000 |
| Meena | 70000 |

```sql
-- who earns the highest salary?
SELECT name FROM employees WHERE salary = (SELECT MAX(salary) FROM employees);
```

**Output**

| name |
|---|
| Arun |

⚠️ If a subquery used with `=` returns more than one row → error *"Subquery returns more than 1 row"*.

## 2. Multi-row subquery: IN, NOT IN, ANY, ALL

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
-- employees in Chennai departments
SELECT name FROM employees
WHERE dept_id IN (SELECT dept_id FROM departments WHERE location = 'Chennai');
```

**Output** – 6 rows

| name |
|---|
| Arun |
| Priya |
| Karthik |
| Divya |
| Meena |
| Suresh |

```sql
-- earns more than ANY (at least one) Sales employee  → > min(45000)
SELECT name FROM employees WHERE salary > ANY (SELECT salary FROM employees WHERE dept_id = 2);
```

**Output** – 8 rows

| name |
|---|
| Arun |
| Priya |
| Karthik |
| Divya |
| Rahul |
| Sneha |
| Meena |
| Anitha |

```sql
-- earns more than ALL Sales employees → > max(80000)
SELECT name FROM employees WHERE salary > ALL (SELECT salary FROM employees WHERE dept_id = 2);
```

**Output**

| name |
|---|
| Arun |

| Operator | Means |
|---|---|
| `IN (list)` | equal to any value |
| `> ANY (list)` | greater than the smallest |
| `> ALL (list)` | greater than the largest |
| `< ANY` | less than the largest |
| `< ALL` | less than the smallest |

## 3. Correlated subquery – uses a column from the outer query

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

Runs **once for every outer row**.
```sql
-- employees earning more than THEIR department's average
SELECT e1.name, e1.dept_id, e1.salary
FROM employees e1
WHERE e1.salary > (SELECT AVG(e2.salary)
                   FROM employees e2
                   WHERE e2.dept_id = e1.dept_id);
```

**Output** – 4 rows

| name | dept_id | salary |
|---|---|---|
| Arun | 1 | 90000 |
| Priya | 1 | 75000 |
| Rahul | 2 | 80000 |
| Meena | 3 | 70000 |

```sql
-- highest paid person in each department
SELECT name, dept_id, salary FROM employees e1
WHERE salary = (SELECT MAX(salary) FROM employees e2 WHERE e2.dept_id = e1.dept_id);
```

**Output** – 3 rows

| name | dept_id | salary |
|---|---|---|
| Arun | 1 | 90000 |
| Rahul | 2 | 80000 |
| Meena | 3 | 70000 |

### Normal vs correlated subquery
| | Normal | Correlated |
|---|---|---|
| Depends on outer query | No | Yes |
| Runs | Once | Once per outer row |
| Can run alone | Yes | No |
| Speed | Faster | Can be slow; often rewrite as JOIN / window function |

## 4. EXISTS / NOT EXISTS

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

Returns TRUE as soon as **one** row is found (stops early).
```sql
-- departments that have at least one employee
SELECT d.dept_name FROM departments d
WHERE EXISTS (SELECT 1 FROM employees e WHERE e.dept_id = d.dept_id);
```

**Output** – 3 rows

| dept_name |
|---|
| Engineering |
| HR |
| Sales |

```sql
-- departments with no employees
SELECT d.dept_name FROM departments d
WHERE NOT EXISTS (SELECT 1 FROM employees e WHERE e.dept_id = d.dept_id);
```

**Output**

| dept_name |
|---|
| Support |

**IN vs EXISTS:** IN compares values from a list (good when the subquery is small); EXISTS only checks presence (good when the subquery table is big and indexed). **NOT IN breaks with NULLs, NOT EXISTS does not** – prefer NOT EXISTS.

## 5. Subquery in FROM (derived table) – must have an alias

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
-- average of department averages
SELECT AVG(dept_avg) FROM (
    SELECT dept_id, AVG(salary) AS dept_avg
    FROM employees WHERE dept_id IS NOT NULL
    GROUP BY dept_id
) AS t;
-- (71250 + 60000 + 55000) / 3 = 62083.33
```

**Output**

| AVG(dept_avg) |
|---|
| 62083.3333333333 |

## 6. Scalar subquery in SELECT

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
SELECT name, salary,
       salary - (SELECT AVG(salary) FROM employees) AS diff_from_avg
FROM employees;
```

**Output** – 10 rows

| name | salary | diff_from_avg |
|---|---|---|
| Arun | 90000 | 27500 |
| Priya | 75000 | 12500 |
| Karthik | 60000 | -2500 |
| Divya | 60000 | -2500 |
| Rahul | 80000 | 17500 |
| Sneha | 55000 | -7500 |
| Vijay | 45000 | -17500 |
| Meena | 70000 | 7500 |
| Suresh | 40000 | -22500 |
| Anitha | 50000 | -12500 |

## 7. Subquery in HAVING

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
-- departments whose average is above the company average
SELECT dept_id, AVG(salary) FROM employees
GROUP BY dept_id
HAVING AVG(salary) > (SELECT AVG(salary) FROM employees);   -- dept 1 (71250)
```

**Output**

| dept_id | AVG(salary) |
|---|---|
| 1 | 71250 |

## 8. CTE – Common Table Expression (`WITH`) – MySQL 8+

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

A named temporary result you can use like a table. Makes long queries readable.
```sql
WITH dept_avg AS (
    SELECT dept_id, AVG(salary) AS avg_sal
    FROM employees
    GROUP BY dept_id
)
SELECT e.name, e.salary, d.avg_sal
FROM employees e
JOIN dept_avg d ON e.dept_id = d.dept_id
WHERE e.salary > d.avg_sal;
```

**Output** – 4 rows

| name | salary | avg_sal |
|---|---|---|
| Arun | 90000 | 71250 |
| Priya | 75000 | 71250 |
| Rahul | 80000 | 60000 |
| Meena | 70000 | 55000 |

Multiple CTEs:
```sql
WITH
  eng AS (SELECT * FROM employees WHERE dept_id = 1),
  rich AS (SELECT * FROM eng WHERE salary > 70000)
SELECT name FROM rich;
```

**Output** – 2 rows

| name |
|---|
| Arun |
| Priya |

## 9. Recursive CTE – hierarchy / sequences

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | manager_id |
|---|---|---|
| 1 | Arun | NULL |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 2 |
| 5 | Rahul | NULL |
| 6 | Sneha | 5 |
| 7 | Vijay | 5 |
| 8 | Meena | NULL |
| 9 | Suresh | 8 |
| 10 | Anitha | NULL |

</div>
</div>

```sql
-- everyone under Arun (emp 1), with level
WITH RECURSIVE team AS (
    SELECT emp_id, name, manager_id, 1 AS level
    FROM employees WHERE emp_id = 1               -- anchor (start)
    UNION ALL
    SELECT e.emp_id, e.name, e.manager_id, t.level + 1
    FROM employees e
    JOIN team t ON e.manager_id = t.emp_id        -- recursive part
)
SELECT * FROM team;
```

**Output** – 4 rows

| emp_id | name | manager_id | level |
|---|---|---|---|
| 1 | Arun | NULL | 1 |
| 2 | Priya | 1 | 2 |
| 3 | Karthik | 1 | 2 |
| 4 | Divya | 2 | 3 |

```sql
-- numbers 1 to 10
WITH RECURSIVE nums AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1 FROM nums WHERE n < 10
)
SELECT n FROM nums;
```

**Output** – 10 rows

| n |
|---|
| 1 |
| 2 |
| 3 |
| 4 |
| 5 |
| 6 |
| 7 |
| 8 |
| 9 |
| 10 |

### Subquery vs CTE vs View vs Temporary table
| | Lives | Reusable | Use |
|---|---|---|---|
| Subquery | inside one query | no | small one-off logic |
| CTE | one statement | within that statement (can reference many times) | readable multi-step queries, recursion |
| View | permanently (saved query) | yes, by everyone | reuse/security |
| Temporary table | the session | yes, in that session | large intermediate results, indexing |

## Practice

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | salary | dept_id | manager_id |
|---|---|---|---|---|
| 1 | Arun | 90000 | 1 | NULL |
| 2 | Priya | 75000 | 1 | 1 |
| 3 | Karthik | 60000 | 1 | 1 |
| 4 | Divya | 60000 | 1 | 2 |
| 5 | Rahul | 80000 | 2 | NULL |
| 6 | Sneha | 55000 | 2 | 5 |
| 7 | Vijay | 45000 | 2 | 5 |
| 8 | Meena | 70000 | 3 | NULL |
| 9 | Suresh | 40000 | 3 | 8 |
| 10 | Anitha | 50000 | NULL | NULL |

</div>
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
</div>

1. Employees who earn the minimum salary → `SELECT name FROM employees WHERE salary = (SELECT MIN(salary) FROM employees);`

   **Output**

   | name |
   |---|
   | Suresh |

2. Employees in the same department as Sneha →
   `SELECT name FROM employees WHERE dept_id = (SELECT dept_id FROM employees WHERE name = 'Sneha') AND name <> 'Sneha';`

   **Output** – 2 rows

   | name |
   |---|
   | Rahul |
   | Vijay |

3. Projects with budget above average budget →
   `SELECT project_name FROM projects WHERE budget > (SELECT AVG(budget) FROM projects);` (avg 250000 → CRM Revamp, Mobile App)

   **Output** – 2 rows

   | project_name |
   |---|
   | CRM Revamp |
   | Mobile App |

4. Employees who are managers →
   `SELECT name FROM employees WHERE emp_id IN (SELECT manager_id FROM employees);`

   **Output** – 4 rows

   | name |
   |---|
   | Arun |
   | Priya |
   | Rahul |
   | Meena |

5. Employees who are NOT managers (careful with NULL!) →
   `SELECT name FROM employees e WHERE NOT EXISTS (SELECT 1 FROM employees x WHERE x.manager_id = e.emp_id);`

   **Output** – 6 rows

   | name |
   |---|
   | Karthik |
   | Divya |
   | Sneha |
   | Vijay |
   | Suresh |
   | Anitha |

   (`NOT IN (SELECT manager_id ...)` returns **nothing** because the list contains NULL.)
