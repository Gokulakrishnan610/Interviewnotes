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

Remember our traps: **Anitha** has no department; **Support** has no employees.

## 1. INNER JOIN
```sql
SELECT e.name, d.dept_name
FROM employees e
INNER JOIN departments d ON e.dept_id = d.dept_id;
```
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
```sql
SELECT e.name, d.dept_name
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id;
```
10 rows: the 9 above **+ `Anitha | NULL`**.

## 3. RIGHT JOIN
```sql
SELECT e.name, d.dept_name
FROM employees e
RIGHT JOIN departments d ON e.dept_id = d.dept_id;
```
10 rows: the 9 above **+ `NULL | Support`**.
(Any RIGHT JOIN can be written as a LEFT JOIN by swapping the tables – most people only use LEFT.)

## 4. FULL OUTER JOIN (MySQL workaround)
```sql
SELECT e.name, d.dept_name FROM employees e LEFT JOIN departments d ON e.dept_id = d.dept_id
UNION
SELECT e.name, d.dept_name FROM employees e RIGHT JOIN departments d ON e.dept_id = d.dept_id;
```
11 rows: 9 matches + `Anitha | NULL` + `NULL | Support`.

## 5. Anti-join: rows with NO match (very common question)
```sql
-- departments with no employees
SELECT d.dept_name
FROM departments d
LEFT JOIN employees e ON d.dept_id = e.dept_id
WHERE e.emp_id IS NULL;                 -- Support

-- employees not working on any project
SELECT e.name
FROM employees e
LEFT JOIN emp_projects ep ON e.emp_id = ep.emp_id
WHERE ep.emp_id IS NULL;                -- Vijay, Suresh, Anitha
```

## 6. SELF JOIN – employee and their manager
```sql
SELECT e.name AS employee, m.name AS manager
FROM employees e
JOIN employees m ON e.manager_id = m.emp_id;
```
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

## 7. CROSS JOIN
```sql
SELECT e.name, d.dept_name FROM employees e CROSS JOIN departments d;   -- 10 × 4 = 40 rows
```
Use: generate all combinations (sizes × colours, every date × every store).

## 8. Joining 3+ tables
```sql
-- who works on which project, in which department
SELECT e.name, p.project_name, ep.role, d.dept_name
FROM emp_projects ep
JOIN employees   e ON ep.emp_id     = e.emp_id
JOIN projects    p ON ep.project_id = p.project_id
JOIN departments d ON p.dept_id     = d.dept_id
ORDER BY p.project_name;
```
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
```sql
-- A: filter in ON → keeps ALL departments, only joins employees with salary > 70000
SELECT d.dept_name, e.name
FROM departments d LEFT JOIN employees e
  ON d.dept_id = e.dept_id AND e.salary > 70000;
-- Engineering-Arun, Engineering-Priya, Sales-Rahul, HR-NULL, Support-NULL

-- B: filter in WHERE → removes rows after the join → behaves like INNER JOIN
SELECT d.dept_name, e.name
FROM departments d LEFT JOIN employees e ON d.dept_id = e.dept_id
WHERE e.salary > 70000;
-- Engineering-Arun, Engineering-Priya, Sales-Rahul
```

## 10. USING
When both columns have the same name:
```sql
SELECT name, dept_name FROM employees JOIN departments USING (dept_id);
```

## Practice
1. Each project with its department name (include projects even if dept missing) →
   `SELECT p.project_name, d.dept_name FROM projects p LEFT JOIN departments d ON p.dept_id = d.dept_id;`
2. Projects nobody works on →
   `SELECT p.project_name FROM projects p LEFT JOIN emp_projects ep ON p.project_id = ep.project_id WHERE ep.project_id IS NULL;` (Chatbot)
3. Employees working in Chennai →
   `SELECT e.name FROM employees e JOIN departments d ON e.dept_id = d.dept_id WHERE d.location = 'Chennai';` (Arun, Priya, Karthik, Divya, Meena, Suresh)
4. Number of employees under each manager →
   `SELECT m.name, COUNT(*) FROM employees e JOIN employees m ON e.manager_id = m.emp_id GROUP BY m.name;` (Arun 2, Priya 1, Rahul 2, Meena 1)
5. If table A has 3 rows and B has 4 rows, max rows of INNER JOIN? **12** (if every row matches every row). Min? **0**. LEFT JOIN min? **3**. CROSS JOIN? exactly **12**.
