# 12 – Set Operations: UNION, UNION ALL, INTERSECT, EXCEPT

Set operators combine the **results** of two SELECTs **vertically** (more rows),
while JOINs combine tables **horizontally** (more columns).

```
 UNION           INTERSECT        EXCEPT (A − B)
 ┌───┬───┬───┐   ┌───┬───┬───┐    ┌───┬───┬───┐
 │███│███│███│   │   │███│   │    │███│   │   │
 └───┴───┴───┘   └───┴───┴───┘    └───┴───┴───┘
   A   ∩   B       A   ∩   B        A   ∩   B
```

**Rules**
1. Same **number** of columns in each SELECT.
2. Compatible **data types** in the same position.
3. Column names come from the **first** SELECT.
4. `ORDER BY` only once, at the very end.

## UNION vs UNION ALL
| | UNION | UNION ALL |
|---|---|---|
| Duplicates | Removed | Kept |
| Speed | Slower (needs sort/dedupe) | Faster |

```sql
SELECT dept_id FROM employees
UNION
SELECT dept_id FROM projects;
-- 1, 2, 3, NULL, 4

SELECT dept_id FROM employees
UNION ALL
SELECT dept_id FROM projects;
-- 15 rows (10 + 5), with duplicates
```

Real use – one list of people from two tables:
```sql
SELECT name, 'Employee' AS type FROM employees
UNION ALL
SELECT dept_name, 'Department' FROM departments
ORDER BY type, name;
```

## INTERSECT (MySQL 8.0.31+) – rows in BOTH
```sql
SELECT dept_id FROM employees
INTERSECT
SELECT dept_id FROM projects;
-- 1, 2, 3
```
Older MySQL:
```sql
SELECT DISTINCT e.dept_id FROM employees e
WHERE e.dept_id IN (SELECT dept_id FROM projects);
```

## EXCEPT (MySQL 8.0.31+; called MINUS in Oracle) – in first, not in second
```sql
SELECT dept_id FROM projects
EXCEPT
SELECT dept_id FROM employees;
-- 4   (Support has a project but no employees)
```
Older MySQL:
```sql
SELECT p.dept_id FROM projects p
WHERE NOT EXISTS (SELECT 1 FROM employees e WHERE e.dept_id = p.dept_id);
```

## JOIN vs UNION
| | JOIN | UNION |
|---|---|---|
| Combines | Columns (side by side) | Rows (one below another) |
| Needs | A related column | Same column count & types |

## Practice
1. All cities from departments, without duplicates → `SELECT location FROM departments UNION SELECT location FROM departments;` (or simply DISTINCT)
2. Employee ids that are in emp_projects AND are managers →
   ```sql
   SELECT emp_id FROM emp_projects
   INTERSECT
   SELECT manager_id FROM employees;
   -- 1, 2, 5, 8
   ```
3. Employees not on any project →
   ```sql
   SELECT emp_id FROM employees
   EXCEPT
   SELECT emp_id FROM emp_projects;
   -- 7, 9, 10
   ```
