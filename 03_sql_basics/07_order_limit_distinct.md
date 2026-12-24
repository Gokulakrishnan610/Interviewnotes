# 07 – ORDER BY, LIMIT / OFFSET, DISTINCT

## 1. ORDER BY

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

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
</div>

```sql
SELECT name, salary FROM employees ORDER BY salary;          -- ASC (default) low → high
```

**Output** – 10 rows

| name | salary |
|---|---|
| Suresh | 40000 |
| Vijay | 45000 |
| Anitha | 50000 |
| Sneha | 55000 |
| Karthik | 60000 |
| Divya | 60000 |
| Meena | 70000 |
| Priya | 75000 |
| Rahul | 80000 |
| Arun | 90000 |

```sql
SELECT name, salary FROM employees ORDER BY salary DESC;     -- high → low
```

**Output** – 10 rows

| name | salary |
|---|---|
| Arun | 90000 |
| Rahul | 80000 |
| Priya | 75000 |
| Meena | 70000 |
| Karthik | 60000 |
| Divya | 60000 |
| Sneha | 55000 |
| Anitha | 50000 |
| Vijay | 45000 |
| Suresh | 40000 |

```sql
SELECT name, dept_id, salary FROM employees
ORDER BY dept_id ASC, salary DESC;                           -- by dept, then highest salary first
```

**Output** – 10 rows

| name | dept_id | salary |
|---|---|---|
| Anitha | NULL | 50000 |
| Arun | 1 | 90000 |
| Priya | 1 | 75000 |
| Karthik | 1 | 60000 |
| Divya | 1 | 60000 |
| Rahul | 2 | 80000 |
| Sneha | 2 | 55000 |
| Vijay | 2 | 45000 |
| Meena | 3 | 70000 |
| Suresh | 3 | 40000 |

```sql
SELECT name, salary * 12 AS yearly FROM employees ORDER BY yearly DESC;   -- by alias
```

**Output** – 10 rows

| name | yearly |
|---|---|
| Arun | 1080000 |
| Rahul | 960000 |
| Priya | 900000 |
| Meena | 840000 |
| Karthik | 720000 |
| Divya | 720000 |
| Sneha | 660000 |
| Anitha | 600000 |
| Vijay | 540000 |
| Suresh | 480000 |

```sql
SELECT name, salary FROM employees ORDER BY 2 DESC;          -- by column position (avoid)
```

**Output** – 10 rows

| name | salary |
|---|---|
| Arun | 90000 |
| Rahul | 80000 |
| Priya | 75000 |
| Meena | 70000 |
| Karthik | 60000 |
| Divya | 60000 |
| Sneha | 55000 |
| Anitha | 50000 |
| Vijay | 45000 |
| Suresh | 40000 |

- NULLs come **first** in ASC and **last** in DESC in MySQL.
- Custom order:
```sql
SELECT dept_name FROM departments ORDER BY FIELD(dept_name, 'HR', 'Sales', 'Engineering', 'Support');
```

**Output** – 4 rows

| dept_name |
|---|
| HR |
| Sales |
| Engineering |
| Support |

## 2. LIMIT and OFFSET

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
SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 3;
```

**Output** – 3 rows

| name | salary |
|---|---|
| Arun | 90000 |
| Rahul | 80000 |
| Priya | 75000 |

```sql
SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 1;   -- skip 1, take 1 → Rahul
```

**Output**

| name | salary |
|---|---|
| Rahul | 80000 |

```sql
SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 1, 1;         -- same: LIMIT offset, count
```

**Output**

| name | salary |
|---|---|
| Rahul | 80000 |

### Pagination
Page size = 5. Page `p` (starting at 1) → `LIMIT 5 OFFSET (p-1)*5`
```sql
SELECT * FROM employees ORDER BY emp_id LIMIT 5 OFFSET 0;   -- page 1
```

**Output** – 5 rows

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 1 | Arun | arun@company.com | M | 90000 | 2019-03-10 | 1 | NULL |
| 2 | Priya | priya@company.com | F | 75000 | 2020-07-01 | 1 | 1 |
| 3 | Karthik | karthik@company.com | M | 60000 | 2021-01-15 | 1 | 1 |
| 4 | Divya | divya@company.com | F | 60000 | 2022-05-20 | 1 | 2 |
| 5 | Rahul | rahul@company.com | M | 80000 | 2018-11-05 | 2 | NULL |

```sql
SELECT * FROM employees ORDER BY emp_id LIMIT 5 OFFSET 5;   -- page 2
```

**Output** – 5 rows

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 6 | Sneha | sneha@company.com | F | 55000 | 2021-09-12 | 2 | 5 |
| 7 | Vijay | vijay@company.com | M | 45000 | 2023-02-01 | 2 | 5 |
| 8 | Meena | meena@company.com | F | 70000 | 2017-06-18 | 3 | NULL |
| 9 | Suresh | suresh@company.com | M | 40000 | 2023-08-08 | 3 | 8 |
| 10 | Anitha | anitha@company.com | F | 50000 | 2024-01-10 | NULL | NULL |

Large OFFSET is slow (DB still reads and skips rows). Better: **keyset pagination**
```sql
SELECT * FROM employees WHERE emp_id > 5 ORDER BY emp_id LIMIT 5;   -- 5 = last id of previous page
```

**Output** – 5 rows

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 6 | Sneha | sneha@company.com | F | 55000 | 2021-09-12 | 2 | 5 |
| 7 | Vijay | vijay@company.com | M | 45000 | 2023-02-01 | 2 | 5 |
| 8 | Meena | meena@company.com | F | 70000 | 2017-06-18 | 3 | NULL |
| 9 | Suresh | suresh@company.com | M | 40000 | 2023-08-08 | 3 | 8 |
| 10 | Anitha | anitha@company.com | F | 50000 | 2024-01-10 | NULL | NULL |

Other databases: SQL Server `TOP 3` / `OFFSET 0 ROWS FETCH NEXT 3 ROWS ONLY`; Oracle `FETCH FIRST 3 ROWS ONLY` / `ROWNUM`.

## 3. DISTINCT – remove duplicate rows

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | gender | dept_id |
|---|---|---|---|
| 1 | Arun | M | 1 |
| 2 | Priya | F | 1 |
| 3 | Karthik | M | 1 |
| 4 | Divya | F | 1 |
| 5 | Rahul | M | 2 |
| 6 | Sneha | F | 2 |
| 7 | Vijay | M | 2 |
| 8 | Meena | F | 3 |
| 9 | Suresh | M | 3 |
| 10 | Anitha | F | NULL |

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
SELECT DISTINCT dept_id FROM employees;
```

**Output** – 4 rows

| dept_id |
|---|
| NULL |
| 1 |
| 2 |
| 3 |

```sql
SELECT DISTINCT location FROM departments;
```

**Output** – 3 rows

| location |
|---|
| Chennai |
| Mumbai |
| Bangalore |

```sql
SELECT DISTINCT dept_id, gender FROM employees;   -- distinct COMBINATIONS
```

**Output** – 7 rows

| dept_id | gender |
|---|---|
| 1 | M |
| 1 | F |
| 2 | M |
| 2 | F |
| 3 | F |
| 3 | M |
| NULL | F |

```sql
SELECT COUNT(DISTINCT dept_id) FROM employees;    -- 3 (NULL not counted)
```

**Output**

| COUNT(DISTINCT dept_id) |
|---|
| 3 |

DISTINCT applies to the **whole selected row**, not just the first column.

## Practice

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | salary | hire_date |
|---|---|---|---|
| 1 | Arun | 90000 | 2019-03-10 |
| 2 | Priya | 75000 | 2020-07-01 |
| 3 | Karthik | 60000 | 2021-01-15 |
| 4 | Divya | 60000 | 2022-05-20 |
| 5 | Rahul | 80000 | 2018-11-05 |
| 6 | Sneha | 55000 | 2021-09-12 |
| 7 | Vijay | 45000 | 2023-02-01 |
| 8 | Meena | 70000 | 2017-06-18 |
| 9 | Suresh | 40000 | 2023-08-08 |
| 10 | Anitha | 50000 | 2024-01-10 |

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
</div>

1. Lowest paid 2 employees → `SELECT name, salary FROM employees ORDER BY salary LIMIT 2;`

   **Output** – 2 rows

   | name | salary |
   |---|---|
   | Suresh | 40000 |
   | Vijay | 45000 |

2. Most recently hired → `SELECT name FROM employees ORDER BY hire_date DESC LIMIT 1;`

   **Output**

   | name |
   |---|
   | Anitha |

3. Third highest salary row → `SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 2;`

   **Output**

   | name | salary |
   |---|---|
   | Priya | 75000 |

4. All different roles in projects → `SELECT DISTINCT role FROM emp_projects;`

   **Output** – 4 rows

   | role |
   |---|
   | Lead |
   | Developer |
   | Tester |
   | Analyst |

5. Employees sorted by name A→Z → `SELECT name FROM employees ORDER BY name;`

   **Output** – 10 rows

   | name |
   |---|
   | Anitha |
   | Arun |
   | Divya |
   | Karthik |
   | Meena |
   | Priya |
   | Rahul |
   | Sneha |
   | Suresh |
   | Vijay |
