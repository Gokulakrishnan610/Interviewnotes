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
```sql
-- employees earning more than the average (62500)
SELECT name, salary FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
-- Arun 90000, Priya 75000, Rahul 80000, Meena 70000

-- who earns the highest salary?
SELECT name FROM employees WHERE salary = (SELECT MAX(salary) FROM employees);   -- Arun
```
⚠️ If a subquery used with `=` returns more than one row → error *"Subquery returns more than 1 row"*.

## 2. Multi-row subquery: IN, NOT IN, ANY, ALL
```sql
-- employees in Chennai departments
SELECT name FROM employees
WHERE dept_id IN (SELECT dept_id FROM departments WHERE location = 'Chennai');
-- Arun, Priya, Karthik, Divya, Meena, Suresh

-- earns more than ANY (at least one) Sales employee  → > min(45000)
SELECT name FROM employees WHERE salary > ANY (SELECT salary FROM employees WHERE dept_id = 2);

-- earns more than ALL Sales employees → > max(80000)
SELECT name FROM employees WHERE salary > ALL (SELECT salary FROM employees WHERE dept_id = 2);   -- Arun
```

| Operator | Means |
|---|---|
| `IN (list)` | equal to any value |
| `> ANY (list)` | greater than the smallest |
| `> ALL (list)` | greater than the largest |
| `< ANY` | less than the largest |
| `< ALL` | less than the smallest |

## 3. Correlated subquery – uses a column from the outer query
Runs **once for every outer row**.
```sql
-- employees earning more than THEIR department's average
SELECT e1.name, e1.dept_id, e1.salary
FROM employees e1
WHERE e1.salary > (SELECT AVG(e2.salary)
                   FROM employees e2
                   WHERE e2.dept_id = e1.dept_id);
```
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
-- Arun (1), Rahul (2), Meena (3)
```

### Normal vs correlated subquery
| | Normal | Correlated |
|---|---|---|
| Depends on outer query | No | Yes |
| Runs | Once | Once per outer row |
| Can run alone | Yes | No |
| Speed | Faster | Can be slow; often rewrite as JOIN / window function |

## 4. EXISTS / NOT EXISTS
Returns TRUE as soon as **one** row is found (stops early).
```sql
-- departments that have at least one employee
SELECT d.dept_name FROM departments d
WHERE EXISTS (SELECT 1 FROM employees e WHERE e.dept_id = d.dept_id);
-- Engineering, Sales, HR

-- departments with no employees
SELECT d.dept_name FROM departments d
WHERE NOT EXISTS (SELECT 1 FROM employees e WHERE e.dept_id = d.dept_id);
-- Support
```
**IN vs EXISTS:** IN compares values from a list (good when the subquery is small); EXISTS only checks presence (good when the subquery table is big and indexed). **NOT IN breaks with NULLs, NOT EXISTS does not** – prefer NOT EXISTS.

## 5. Subquery in FROM (derived table) – must have an alias
```sql
-- average of department averages
SELECT AVG(dept_avg) FROM (
    SELECT dept_id, AVG(salary) AS dept_avg
    FROM employees WHERE dept_id IS NOT NULL
    GROUP BY dept_id
) AS t;
-- (71250 + 60000 + 55000) / 3 = 62083.33
```

## 6. Scalar subquery in SELECT
```sql
SELECT name, salary,
       salary - (SELECT AVG(salary) FROM employees) AS diff_from_avg
FROM employees;
```

## 7. Subquery in HAVING
```sql
-- departments whose average is above the company average
SELECT dept_id, AVG(salary) FROM employees
GROUP BY dept_id
HAVING AVG(salary) > (SELECT AVG(salary) FROM employees);   -- dept 1 (71250)
```

## 8. CTE – Common Table Expression (`WITH`) – MySQL 8+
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

Multiple CTEs:
```sql
WITH
  eng AS (SELECT * FROM employees WHERE dept_id = 1),
  rich AS (SELECT * FROM eng WHERE salary > 70000)
SELECT name FROM rich;     -- Arun, Priya
```

## 9. Recursive CTE – hierarchy / sequences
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

### Subquery vs CTE vs View vs Temporary table
| | Lives | Reusable | Use |
|---|---|---|---|
| Subquery | inside one query | no | small one-off logic |
| CTE | one statement | within that statement (can reference many times) | readable multi-step queries, recursion |
| View | permanently (saved query) | yes, by everyone | reuse/security |
| Temporary table | the session | yes, in that session | large intermediate results, indexing |

## Practice
1. Employees who earn the minimum salary → `SELECT name FROM employees WHERE salary = (SELECT MIN(salary) FROM employees);` (Suresh)
2. Employees in the same department as Sneha →
   `SELECT name FROM employees WHERE dept_id = (SELECT dept_id FROM employees WHERE name = 'Sneha') AND name <> 'Sneha';` (Rahul, Vijay)
3. Projects with budget above average budget →
   `SELECT project_name FROM projects WHERE budget > (SELECT AVG(budget) FROM projects);` (avg 250000 → CRM Revamp, Mobile App)
4. Employees who are managers →
   `SELECT name FROM employees WHERE emp_id IN (SELECT manager_id FROM employees);` (Arun, Priya, Rahul, Meena)
5. Employees who are NOT managers (careful with NULL!) →
   `SELECT name FROM employees e WHERE NOT EXISTS (SELECT 1 FROM employees x WHERE x.manager_id = e.emp_id);`
   (`NOT IN (SELECT manager_id ...)` returns **nothing** because the list contains NULL.)
