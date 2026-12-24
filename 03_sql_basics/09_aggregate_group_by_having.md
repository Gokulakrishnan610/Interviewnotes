# 09 – Aggregate Functions, GROUP BY, HAVING

## 1. Aggregate functions (many rows → one value)

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|
| 1 | Arun | 90000 | 2019-03-10 | 1 | NULL |
| 2 | Priya | 75000 | 2020-07-01 | 1 | 1 |
| 3 | Karthik | 60000 | 2021-01-15 | 1 | 1 |
| 4 | Divya | 60000 | 2022-05-20 | 1 | 2 |
| 5 | Rahul | 80000 | 2018-11-05 | 2 | NULL |
| 6 | Sneha | 55000 | 2021-09-12 | 2 | 5 |
| 7 | Vijay | 45000 | 2023-02-01 | 2 | 5 |
| 8 | Meena | 70000 | 2017-06-18 | 3 | NULL |
| 9 | Suresh | 40000 | 2023-08-08 | 3 | 8 |
| 10 | Anitha | 50000 | 2024-01-10 | NULL | NULL |

</div>
</div>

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
SELECT COUNT(*)                FROM employees;
```

**Output**

| COUNT(\*) |
|---|
| 10 |

```sql
SELECT COUNT(dept_id)          FROM employees;   -- 9   (Anitha's NULL skipped)
```

**Output**

| COUNT(dept_id) |
|---|
| 9 |

```sql
SELECT COUNT(manager_id)       FROM employees;
```

**Output**

| COUNT(manager_id) |
|---|
| 6 |

```sql
SELECT COUNT(DISTINCT dept_id) FROM employees;
```

**Output**

| COUNT(DISTINCT dept_id) |
|---|
| 3 |

```sql
SELECT SUM(salary), AVG(salary), MIN(salary), MAX(salary) FROM employees;
```

**Output**

| SUM(salary) | AVG(salary) | MIN(salary) | MAX(salary) |
|---|---|---|---|
| 625000 | 62500 | 40000 | 90000 |

```sql
SELECT MIN(hire_date), MAX(hire_date) FROM employees;
```

**Output**

| MIN(hire_date) | MAX(hire_date) |
|---|---|
| 2017-06-18 | 2024-01-10 |

## 2. GROUP BY – one result row per group

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | gender | salary | dept_id |
|---|---|---|---|---|
| 1 | Arun | M | 90000 | 1 |
| 2 | Priya | F | 75000 | 1 |
| 3 | Karthik | M | 60000 | 1 |
| 4 | Divya | F | 60000 | 1 |
| 5 | Rahul | M | 80000 | 2 |
| 6 | Sneha | F | 55000 | 2 |
| 7 | Vijay | M | 45000 | 2 |
| 8 | Meena | F | 70000 | 3 |
| 9 | Suresh | M | 40000 | 3 |
| 10 | Anitha | F | 50000 | NULL |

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

**Output** – 4 rows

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
```

**Output**

```text
ERROR 1055 (42000): Expression #2 of SELECT list is not in GROUP BY clause and contains nonaggregated column 'company.employees.name' which is not functionally dependent on columns in GROUP BY clause; this is incompatible with sql_mode=only_full_group_by
```

```sql
SELECT dept_id, GROUP_CONCAT(name) FROM employees GROUP BY dept_id;  -- ✅
```

**Output** – 4 rows

| dept_id | GROUP_CONCAT(name) |
|---|---|
| NULL | Anitha |
| 1 | Arun,Priya,Karthik,Divya |
| 2 | Rahul,Sneha,Vijay |
| 3 | Meena,Suresh |

### Group by more than one column
```sql
SELECT dept_id, gender, COUNT(*) FROM employees
WHERE dept_id IS NOT NULL
GROUP BY dept_id, gender
ORDER BY dept_id, gender;
```

**Output** – 6 rows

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
```

**Output** – 4 rows

| dept_name | emp_count |
|---|---|
| Engineering | 4 |
| HR | 2 |
| Sales | 3 |
| Support | 0 |

(`COUNT(e.emp_id)` gives 0 for Support; `COUNT(*)` would wrongly give 1.)

## 3. HAVING – filter groups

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
SELECT dept_id, COUNT(*) AS emp_count
FROM employees
GROUP BY dept_id
HAVING COUNT(*) > 2;
```

**Output** – 2 rows

| dept_id | emp_count |
|---|---|
| 1 | 4 |
| 2 | 3 |

```sql
-- departments whose average salary is above 58000
SELECT dept_id, AVG(salary) FROM employees GROUP BY dept_id HAVING AVG(salary) > 58000;
```

**Output** – 2 rows

| dept_id | AVG(salary) |
|---|---|
| 1 | 71250 |
| 2 | 60000 |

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

**Output** – 2 rows

| dept_id | COUNT(\*) |
|---|---|
| 1 | 4 |
| 2 | 2 |

## 4. WITH ROLLUP – subtotals and grand total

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
SELECT dept_id, SUM(salary) FROM employees GROUP BY dept_id WITH ROLLUP;
-- last row (dept_id NULL) = grand total 625000
```

**Output** – 5 rows

| dept_id | SUM(salary) |
|---|---|
| NULL | 50000 |
| 1 | 285000 |
| 2 | 180000 |
| 3 | 110000 |
| NULL | 625000 |

## Practice

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | gender | salary | hire_date | dept_id |
|---|---|---|---|---|---|
| 1 | Arun | M | 90000 | 2019-03-10 | 1 |
| 2 | Priya | F | 75000 | 2020-07-01 | 1 |
| 3 | Karthik | M | 60000 | 2021-01-15 | 1 |
| 4 | Divya | F | 60000 | 2022-05-20 | 1 |
| 5 | Rahul | M | 80000 | 2018-11-05 | 2 |
| 6 | Sneha | F | 55000 | 2021-09-12 | 2 |
| 7 | Vijay | M | 45000 | 2023-02-01 | 2 |
| 8 | Meena | F | 70000 | 2017-06-18 | 3 |
| 9 | Suresh | M | 40000 | 2023-08-08 | 3 |
| 10 | Anitha | F | 50000 | 2024-01-10 | NULL |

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

1. Number of male and female employees → `SELECT gender, COUNT(*) FROM employees GROUP BY gender;`

   **Output** – 2 rows

   | gender | COUNT(\*) |
   |---|---|
   | M | 5 |
   | F | 5 |

2. Average salary by gender → `SELECT gender, AVG(salary) FROM employees GROUP BY gender;`

   **Output** – 2 rows

   | gender | AVG(salary) |
   |---|---|
   | M | 63000 |
   | F | 62000 |

3. Number of employees on each project
   ```sql
   SELECT project_id, COUNT(*) FROM emp_projects GROUP BY project_id;
   ```

   **Output** – 4 rows

   | project_id | COUNT(\*) |
   |---|---|
   | 101 | 2 |
   | 102 | 3 |
   | 103 | 2 |
   | 104 | 1 |

4. Employees working on more than one project
   ```sql
   SELECT emp_id, COUNT(*) FROM emp_projects GROUP BY emp_id HAVING COUNT(*) > 1;   -- emp 2
   ```

   **Output**

   | emp_id | COUNT(\*) |
   |---|---|
   | 2 | 2 |

5. Departments whose total project budget > 3 lakh
   ```sql
   SELECT dept_id, SUM(budget) FROM projects GROUP BY dept_id HAVING SUM(budget) > 300000;   -- dept 1 (800000)
   ```

   **Output**

   | dept_id | SUM(budget) |
   |---|---|
   | 1 | 800000 |

6. Hires per year → `SELECT YEAR(hire_date) y, COUNT(*) FROM employees GROUP BY y ORDER BY y;`

   **Output** – 8 rows

   | y | COUNT(\*) |
   |---|---|
   | 2017 | 1 |
   | 2018 | 1 |
   | 2019 | 1 |
   | 2020 | 1 |
   | 2021 | 2 |
   | 2022 | 1 |
   | 2023 | 2 |
   | 2024 | 1 |

7. All employee names per department in one line → `SELECT dept_id, GROUP_CONCAT(name ORDER BY name SEPARATOR ', ') FROM employees GROUP BY dept_id;`

   **Output** – 4 rows

   | dept_id | GROUP_CONCAT(name ORDER BY name SEPARATOR ', ') |
   |---|---|
   | NULL | Anitha |
   | 1 | Arun, Divya, Karthik, Priya |
   | 2 | Rahul, Sneha, Vijay |
   | 3 | Meena, Suresh |
