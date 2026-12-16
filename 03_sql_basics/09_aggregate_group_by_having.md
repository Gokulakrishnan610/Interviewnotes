# 09 – Aggregate Functions, GROUP BY, HAVING

## 1. Aggregate functions (many rows → one value)

| Function | Meaning | NULLs |
|---|---|---|
| `COUNT(*)` | number of rows | counts all rows |
| `COUNT(col)` | number of non-NULL values | ignored |
| `COUNT(DISTINCT col)` | number of different non-NULL values | ignored |
| `SUM(col)` | total | ignored |
| `AVG(col)` | average | ignored (not counted as 0!) |
| `MIN(col)` / `MAX(col)` | smallest / largest (works on numbers, strings, dates) | ignored |
| `GROUP_CONCAT(col)` | joins values into one string (MySQL) | ignored |

```sql
SELECT COUNT(*)                FROM employees;   -- 10
SELECT COUNT(dept_id)          FROM employees;   -- 9   (Anitha's NULL skipped)
SELECT COUNT(manager_id)       FROM employees;   -- 6
SELECT COUNT(DISTINCT dept_id) FROM employees;   -- 3
SELECT SUM(salary), AVG(salary), MIN(salary), MAX(salary) FROM employees;
-- 625000, 62500, 40000, 90000
SELECT MIN(hire_date), MAX(hire_date) FROM employees;   -- 2017-06-18, 2024-01-10
```

## 2. GROUP BY – one result row per group

```mermaid
flowchart LR
    A[10 employee rows] --> B{GROUP BY dept_id}
    B --> G1[dept 1: Arun, Priya, Karthik, Divya]
    B --> G2[dept 2: Rahul, Sneha, Vijay]
    B --> G3[dept 3: Meena, Suresh]
    B --> G4[NULL: Anitha]
    G1 --> R1[1 row: count 4, avg 71250]
    G2 --> R2[1 row: count 3, avg 60000]
    G3 --> R3[1 row: count 2, avg 55000]
    G4 --> R4[1 row: count 1, avg 50000]
```

```sql
SELECT dept_id,
       COUNT(*)    AS emp_count,
       SUM(salary) AS total,
       AVG(salary) AS average,
       MAX(salary) AS highest
FROM employees
GROUP BY dept_id;
```
| dept_id | emp_count | total | average | highest |
|---|---|---|---|---|
| NULL | 1 | 50000 | 50000 | 50000 |
| 1 | 4 | 285000 | 71250 | 90000 |
| 2 | 3 | 180000 | 60000 | 80000 |
| 3 | 2 | 110000 | 55000 | 70000 |

Note: NULLs form **their own group**.

### Rule: every column in SELECT must be in GROUP BY or inside an aggregate
```sql
SELECT dept_id, name, COUNT(*) FROM employees GROUP BY dept_id;   -- ❌ which name? error (ONLY_FULL_GROUP_BY)
SELECT dept_id, GROUP_CONCAT(name) FROM employees GROUP BY dept_id;  -- ✅
```

### Group by more than one column
```sql
SELECT dept_id, gender, COUNT(*) FROM employees
WHERE dept_id IS NOT NULL
GROUP BY dept_id, gender
ORDER BY dept_id, gender;
```
| dept_id | gender | COUNT(*) |
|---|---|---|
| 1 | F | 2 |
| 1 | M | 2 |
| 2 | F | 1 |
| 2 | M | 2 |
| 3 | F | 1 |
| 3 | M | 1 |

### Group by with join (names instead of ids)
```sql
SELECT d.dept_name, COUNT(e.emp_id) AS emp_count
FROM departments d
LEFT JOIN employees e ON d.dept_id = e.dept_id
GROUP BY d.dept_name;
-- Engineering 4, Sales 3, HR 2, Support 0
```
(`COUNT(e.emp_id)` gives 0 for Support; `COUNT(*)` would wrongly give 1.)

## 3. HAVING – filter groups

```sql
SELECT dept_id, COUNT(*) AS emp_count
FROM employees
GROUP BY dept_id
HAVING COUNT(*) > 2;
```
| dept_id | emp_count |
|---|---|
| 1 | 4 |
| 2 | 3 |

```sql
-- departments whose average salary is above 58000
SELECT dept_id, AVG(salary) FROM employees GROUP BY dept_id HAVING AVG(salary) > 58000;
-- 1 (71250), 2 (60000)
```

### WHERE vs HAVING (very common)
| | WHERE | HAVING |
|---|---|---|
| Filters | individual **rows** | **groups** |
| Runs | **before** GROUP BY | **after** GROUP BY |
| Aggregates allowed | ❌ `WHERE COUNT(*) > 2` is an error | ✅ |
| Without GROUP BY | normal | treats the whole table as one group |

```sql
-- both together: among employees earning > 50000, which depts have 2+ such people?
SELECT dept_id, COUNT(*) FROM employees
WHERE salary > 50000            -- row filter first
GROUP BY dept_id
HAVING COUNT(*) >= 2;           -- group filter after
-- dept 1 (4), dept 2 (2: Rahul, Sneha)
```

## 4. WITH ROLLUP – subtotals and grand total
```sql
SELECT dept_id, SUM(salary) FROM employees GROUP BY dept_id WITH ROLLUP;
-- last row (dept_id NULL) = grand total 625000
```

## Practice
1. Number of male and female employees → `SELECT gender, COUNT(*) FROM employees GROUP BY gender;` (F 5, M 5)
2. Average salary by gender → `SELECT gender, AVG(salary) FROM employees GROUP BY gender;` (F 62000, M 63000)
3. Number of employees on each project
   ```sql
   SELECT project_id, COUNT(*) FROM emp_projects GROUP BY project_id;
   -- 101: 2, 102: 3, 103: 2, 104: 1
   ```
4. Employees working on more than one project
   ```sql
   SELECT emp_id, COUNT(*) FROM emp_projects GROUP BY emp_id HAVING COUNT(*) > 1;   -- emp 2
   ```
5. Departments whose total project budget > 3 lakh
   ```sql
   SELECT dept_id, SUM(budget) FROM projects GROUP BY dept_id HAVING SUM(budget) > 300000;   -- dept 1 (800000)
   ```
6. Hires per year → `SELECT YEAR(hire_date) y, COUNT(*) FROM employees GROUP BY y ORDER BY y;`
7. All employee names per department in one line → `SELECT dept_id, GROUP_CONCAT(name ORDER BY name SEPARATOR ', ') FROM employees GROUP BY dept_id;`
