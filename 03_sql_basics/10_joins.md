# 10 – JOINs

A **JOIN** combines rows from two or more tables using a related column (usually PK ↔ FK).

```mermaid
flowchart LR
    E[employees.dept_id] -- matches --> D[departments.dept_id]
```

## Types of joins at a glance

```
 INNER JOIN         LEFT JOIN          RIGHT JOIN         FULL OUTER JOIN
   ┌───┬───┐        ┌───┬───┐          ┌───┬───┐          ┌───┬───┐
   │ A │███│ B      │███│███│ B      A │ A │███│███       │███│███│███
   └───┴───┘        └───┴───┘          └───┴───┘          └───┴───┘
 only matches     all of A +         all of B +         everything
                  matches of B       matches of A
```

| Join | Returns |
|---|---|
| `INNER JOIN` (or `JOIN`) | Only rows that match in **both** tables |
| `LEFT JOIN` (LEFT OUTER) | **All** rows from left + matches from right (NULL if none) |
| `RIGHT JOIN` (RIGHT OUTER) | **All** rows from right + matches from left |
| `FULL OUTER JOIN` | All rows from both (MySQL: not supported → use `LEFT UNION RIGHT`) |
| `CROSS JOIN` | Every row × every row (Cartesian product) |
| `SELF JOIN` | Table joined with itself |
| `NATURAL JOIN` | Auto-joins on same-named columns (avoid – risky) |

## The two example tables

Every join below uses these two tables. `dept_id` is the column they share.

<div class="io">
<div>

**Left table: `employees`**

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

**Right table: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
</div>

Two rows have **no partner**: **Anitha** has no department, and **Support** has no employees.
The join type decides what happens to them:

| Row | Partner found? | INNER | LEFT | RIGHT | FULL |
|---|---|---|---|---|---|
| Arun (dept 1) | Engineering | Arun, Engineering | Arun, Engineering | Arun, Engineering | Arun, Engineering |
| Anitha (dept NULL) | none | dropped | Anitha, NULL | dropped | Anitha, NULL |
| Support (dept 4) | none | dropped | dropped | NULL, Support | NULL, Support |
| **Total rows** | | **9** | **10** | **10** | **11** |

## 1. INNER JOIN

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
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
</div>

```sql
SELECT e.name, d.dept_name
FROM employees e
INNER JOIN departments d ON e.dept_id = d.dept_id;
```

**Output** – 9 rows

| name | dept_name |
|---|---|
| Arun | Engineering |
| Priya | Engineering |
| Karthik | Engineering |
| Divya | Engineering |
| Rahul | Sales |
| Sneha | Sales |
| Vijay | Sales |
| Meena | HR |
| Suresh | HR |

9 rows → **Anitha missing** (NULL dept), **Support missing** (no employee).

## 2. LEFT JOIN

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
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
</div>

```sql
SELECT e.name, d.dept_name
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id;
```

**Output** – 10 rows

| name | dept_name |
|---|---|
| Arun | Engineering |
| Priya | Engineering |
| Karthik | Engineering |
| Divya | Engineering |
| Rahul | Sales |
| Sneha | Sales |
| Vijay | Sales |
| Meena | HR |
| Suresh | HR |
| Anitha | NULL |

10 rows: the 9 above **+ `Anitha | NULL`**.

## 3. RIGHT JOIN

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
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
</div>

```sql
SELECT e.name, d.dept_name
FROM employees e
RIGHT JOIN departments d ON e.dept_id = d.dept_id;
```

**Output** – 10 rows

| name | dept_name |
|---|---|
| Divya | Engineering |
| Karthik | Engineering |
| Priya | Engineering |
| Arun | Engineering |
| Suresh | HR |
| Meena | HR |
| Vijay | Sales |
| Sneha | Sales |
| Rahul | Sales |
| NULL | Support |

10 rows: the 9 above **+ `NULL | Support`**.
(Any RIGHT JOIN can be written as a LEFT JOIN by swapping the tables – most people only use LEFT.)

## 4. FULL OUTER JOIN (MySQL workaround)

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
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
</div>

```sql
SELECT e.name, d.dept_name FROM employees e LEFT JOIN departments d ON e.dept_id = d.dept_id
UNION
SELECT e.name, d.dept_name FROM employees e RIGHT JOIN departments d ON e.dept_id = d.dept_id;
```

**Output** – 11 rows

| name | dept_name |
|---|---|
| Arun | Engineering |
| Priya | Engineering |
| Karthik | Engineering |
| Divya | Engineering |
| Rahul | Sales |
| Sneha | Sales |
| Vijay | Sales |
| Meena | HR |
| Suresh | HR |
| Anitha | NULL |
| NULL | Support |

11 rows: 9 matches + `Anitha | NULL` + `NULL | Support`.

## 5. Anti-join: rows with NO match (very common question)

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
<div>

**Input: `emp_projects`**

| emp_id | project_id |
|---|---|
| 1 | 101 |
| 2 | 101 |
| 2 | 102 |
| 3 | 102 |
| 4 | 102 |
| 5 | 103 |
| 6 | 103 |
| 8 | 104 |

</div>
</div>

```sql
-- departments with no employees
SELECT d.dept_name
FROM departments d
LEFT JOIN employees e ON d.dept_id = e.dept_id
WHERE e.emp_id IS NULL;
```

**Output**

| dept_name |
|---|
| Support |

```sql
-- employees not working on any project
SELECT e.name
FROM employees e
LEFT JOIN emp_projects ep ON e.emp_id = ep.emp_id
WHERE ep.emp_id IS NULL;
```

**Output** – 3 rows

| name |
|---|
| Vijay |
| Suresh |
| Anitha |

## 6. SELF JOIN – employee and their manager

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
SELECT e.name AS employee, m.name AS manager
FROM employees e
JOIN employees m ON e.manager_id = m.emp_id;
```

**Output** – 6 rows

| employee | manager |
|---|---|
| Priya | Arun |
| Karthik | Arun |
| Divya | Priya |
| Sneha | Rahul |
| Vijay | Rahul |
| Suresh | Meena |

Use `LEFT JOIN` to also list people without a manager (manager = NULL).

```sql
-- employees earning more than their manager (empty for our data, but classic question)
SELECT e.name, e.salary, m.name AS manager, m.salary AS mgr_salary
FROM employees e JOIN employees m ON e.manager_id = m.emp_id
WHERE e.salary > m.salary;
```

**Output:** no rows (nothing matches).

## 7. CROSS JOIN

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
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
</div>

```sql
SELECT e.name, d.dept_name FROM employees e CROSS JOIN departments d;   -- 10 × 4 = 40 rows
```

**Output** – 40 rows, first 8 shown

| name | dept_name |
|---|---|
| Arun | Support |
| Arun | Sales |
| Arun | HR |
| Arun | Engineering |
| Priya | Support |
| Priya | Sales |
| Priya | HR |
| Priya | Engineering |
| … | … |

Use: generate all combinations (sizes × colours, every date × every store).

## 8. Joining 3+ tables

<div class="io">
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
<div>

**Input: `projects`**

| project_id | project_name | dept_id |
|---|---|---|
| 101 | CRM Revamp | 1 |
| 102 | Mobile App | 1 |
| 103 | Sales Portal | 2 |
| 104 | Hiring Tool | 3 |
| 105 | Chatbot | 4 |

</div>
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
</div>

```sql
-- who works on which project, in which department
SELECT e.name, p.project_name, ep.role, d.dept_name
FROM emp_projects ep
JOIN employees   e ON ep.emp_id     = e.emp_id
JOIN projects    p ON ep.project_id = p.project_id
JOIN departments d ON p.dept_id     = d.dept_id
ORDER BY p.project_name;
```

**Output** – 8 rows

| name | project_name | role | dept_name |
|---|---|---|---|
| Arun | CRM Revamp | Lead | Engineering |
| Priya | CRM Revamp | Developer | Engineering |
| Meena | Hiring Tool | Lead | HR |
| Priya | Mobile App | Developer | Engineering |
| Karthik | Mobile App | Developer | Engineering |
| Divya | Mobile App | Tester | Engineering |
| Rahul | Sales Portal | Lead | Sales |
| Sneha | Sales Portal | Analyst | Sales |

## 9. ON vs WHERE in a LEFT JOIN (tricky!)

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
-- A: filter in ON → keeps ALL departments, only joins employees with salary > 70000
SELECT d.dept_name, e.name
FROM departments d LEFT JOIN employees e
  ON d.dept_id = e.dept_id AND e.salary > 70000;
-- Engineering-Arun, Engineering-Priya, Sales-Rahul, HR-NULL, Support-NULL
```

**Output** – 5 rows

| dept_name | name |
|---|---|
| Engineering | Priya |
| Engineering | Arun |
| HR | NULL |
| Sales | Rahul |
| Support | NULL |

```sql
-- B: filter in WHERE → removes rows after the join → behaves like INNER JOIN
SELECT d.dept_name, e.name
FROM departments d LEFT JOIN employees e ON d.dept_id = e.dept_id
WHERE e.salary > 70000;
-- Engineering-Arun, Engineering-Priya, Sales-Rahul
```

**Output** – 3 rows

| dept_name | name |
|---|---|
| Engineering | Arun |
| Engineering | Priya |
| Sales | Rahul |

## 10. USING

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
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
</div>

When both columns have the same name:
```sql
SELECT name, dept_name FROM employees JOIN departments USING (dept_id);
```

**Output** – 9 rows

| name | dept_name |
|---|---|
| Arun | Engineering |
| Priya | Engineering |
| Karthik | Engineering |
| Divya | Engineering |
| Rahul | Sales |
| Sneha | Sales |
| Vijay | Sales |
| Meena | HR |
| Suresh | HR |

## Practice

<div class="io">
<div>

**Input: `projects`**

| project_id | project_name | dept_id |
|---|---|---|
| 101 | CRM Revamp | 1 |
| 102 | Mobile App | 1 |
| 103 | Sales Portal | 2 |
| 104 | Hiring Tool | 3 |
| 105 | Chatbot | 4 |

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
<div>

**Input: `emp_projects`**

| emp_id | project_id |
|---|---|
| 1 | 101 |
| 2 | 101 |
| 2 | 102 |
| 3 | 102 |
| 4 | 102 |
| 5 | 103 |
| 6 | 103 |
| 8 | 104 |

</div>
<div>

**Input: `employees`**

| emp_id | name | dept_id | manager_id |
|---|---|---|---|
| 1 | Arun | 1 | NULL |
| 2 | Priya | 1 | 1 |
| 3 | Karthik | 1 | 1 |
| 4 | Divya | 1 | 2 |
| 5 | Rahul | 2 | NULL |
| 6 | Sneha | 2 | 5 |
| 7 | Vijay | 2 | 5 |
| 8 | Meena | 3 | NULL |
| 9 | Suresh | 3 | 8 |
| 10 | Anitha | NULL | NULL |

</div>
</div>

1. Each project with its department name (include projects even if dept missing) →
   `SELECT p.project_name, d.dept_name FROM projects p LEFT JOIN departments d ON p.dept_id = d.dept_id;`

   **Output** – 5 rows

   | project_name | dept_name |
   |---|---|
   | CRM Revamp | Engineering |
   | Mobile App | Engineering |
   | Sales Portal | Sales |
   | Hiring Tool | HR |
   | Chatbot | Support |

2. Projects nobody works on →
   `SELECT p.project_name FROM projects p LEFT JOIN emp_projects ep ON p.project_id = ep.project_id WHERE ep.project_id IS NULL;`

   **Output**

   | project_name |
   |---|
   | Chatbot |

3. Employees working in Chennai →
   `SELECT e.name FROM employees e JOIN departments d ON e.dept_id = d.dept_id WHERE d.location = 'Chennai';`

   **Output** – 6 rows

   | name |
   |---|
   | Arun |
   | Priya |
   | Karthik |
   | Divya |
   | Meena |
   | Suresh |

4. Number of employees under each manager →
   `SELECT m.name, COUNT(*) FROM employees e JOIN employees m ON e.manager_id = m.emp_id GROUP BY m.name;`

   **Output** – 4 rows

   | name | COUNT(\*) |
   |---|---|
   | Arun | 2 |
   | Priya | 1 |
   | Rahul | 2 |
   | Meena | 1 |

5. If table A has 3 rows and B has 4 rows, max rows of INNER JOIN? **12** (if every row matches every row). Min? **0**. LEFT JOIN min? **3**. CROSS JOIN? exactly **12**.
