# 15 – Window Functions (MySQL 8+)

A window function calculates over a **set of related rows** but – unlike GROUP BY –
it **keeps every row** in the output.

```
GROUP BY dept_id      → 1 row per department
OVER (PARTITION BY)   → every employee row + the department value next to it
```

Syntax:
```sql
function_name() OVER (
    PARTITION BY column     -- optional: split into groups
    ORDER BY column         -- optional: order inside each group
    ROWS/RANGE frame        -- optional: which rows to look at
)
```

## 1. Aggregate as a window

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
SELECT name, dept_id, salary,
       AVG(salary) OVER (PARTITION BY dept_id) AS dept_avg,
       salary - AVG(salary) OVER (PARTITION BY dept_id) AS diff,
       SUM(salary) OVER () AS company_total
FROM employees;
```

**Output** – 10 rows

| name | dept_id | salary | dept_avg | diff | company_total |
|---|---|---|---|---|---|
| Anitha | NULL | 50000 | 50000 | 0 | 625000 |
| Arun | 1 | 90000 | 71250 | 18750 | 625000 |
| Priya | 1 | 75000 | 71250 | 3750 | 625000 |
| Karthik | 1 | 60000 | 71250 | -11250 | 625000 |
| Divya | 1 | 60000 | 71250 | -11250 | 625000 |
| Rahul | 2 | 80000 | 60000 | 20000 | 625000 |
| Sneha | 2 | 55000 | 60000 | -5000 | 625000 |
| Vijay | 2 | 45000 | 60000 | -15000 | 625000 |
| Meena | 3 | 70000 | 55000 | 15000 | 625000 |
| Suresh | 3 | 40000 | 55000 | -15000 | 625000 |

## 2. Ranking: ROW_NUMBER, RANK, DENSE_RANK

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
SELECT name, salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC) AS row_num,
       RANK()       OVER (ORDER BY salary DESC) AS rnk,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS dense_rnk
FROM employees;
```

**Output** – 10 rows

| name | salary | row_num | rnk | dense_rnk |
|---|---|---|---|---|
| Arun | 90000 | 1 | 1 | 1 |
| Rahul | 80000 | 2 | 2 | 2 |
| Priya | 75000 | 3 | 3 | 3 |
| Meena | 70000 | 4 | 4 | 4 |
| Karthik | 60000 | 5 | **5** | **5** |
| Divya | 60000 | 6 | **5** | **5** |
| Sneha | 55000 | 7 | **7** | **6** |
| Anitha | 50000 | 8 | 8 | 7 |
| Vijay | 45000 | 9 | 9 | 8 |
| Suresh | 40000 | 10 | 10 | 9 |

| Function | Ties | Gaps after tie |
|---|---|---|
| `ROW_NUMBER()` | always unique 1,2,3… (tie order random) | – |
| `RANK()` | same rank | **yes** (5,5,**7**) |
| `DENSE_RANK()` | same rank | **no** (5,5,**6**) |

### Top N per group (most asked window question)
```sql
-- top 2 earners in each department
SELECT * FROM (
    SELECT name, dept_id, salary,
           DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rnk
    FROM employees
    WHERE dept_id IS NOT NULL
) t
WHERE rnk <= 2;
```

**Output** – 6 rows

| name | dept_id | salary | rnk |
|---|---|---|---|
| Arun | 1 | 90000 | 1 |
| Priya | 1 | 75000 | 2 |
| Rahul | 2 | 80000 | 1 |
| Sneha | 2 | 55000 | 2 |
| Meena | 3 | 70000 | 1 |
| Suresh | 3 | 40000 | 2 |

(You cannot use a window function directly in WHERE – wrap it in a subquery or CTE.)

## 3. NTILE – split into buckets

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
SELECT name, salary, NTILE(4) OVER (ORDER BY salary DESC) AS quartile FROM employees;
```

**Output** – 10 rows

| name | salary | quartile |
|---|---|---|
| Arun | 90000 | 1 |
| Rahul | 80000 | 1 |
| Priya | 75000 | 1 |
| Meena | 70000 | 2 |
| Karthik | 60000 | 2 |
| Divya | 60000 | 2 |
| Sneha | 55000 | 3 |
| Anitha | 50000 | 3 |
| Vijay | 45000 | 4 |
| Suresh | 40000 | 4 |

## 4. LAG and LEAD – look at previous / next row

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
</div>

```sql
SELECT name, hire_date, salary,
       LAG(salary)  OVER (ORDER BY hire_date) AS prev_hire_salary,
       LEAD(name)   OVER (ORDER BY hire_date) AS next_hired
FROM employees;
```

**Output** – 10 rows

| name | hire_date | salary | prev_hire_salary | next_hired |
|---|---|---|---|---|
| Meena | 2017-06-18 | 70000 | NULL | Rahul |
| Rahul | 2018-11-05 | 80000 | 70000 | Arun |
| Arun | 2019-03-10 | 90000 | 80000 | Priya |
| Priya | 2020-07-01 | 75000 | 90000 | Karthik |
| Karthik | 2021-01-15 | 60000 | 75000 | Sneha |
| Sneha | 2021-09-12 | 55000 | 60000 | Divya |
| Divya | 2022-05-20 | 60000 | 55000 | Vijay |
| Vijay | 2023-02-01 | 45000 | 60000 | Suresh |
| Suresh | 2023-08-08 | 40000 | 45000 | Anitha |
| Anitha | 2024-01-10 | 50000 | 40000 | NULL |

`LAG(col, n, default)` → n rows back, default instead of NULL. Use for month-over-month growth,
gaps between events, comparing with previous value.

## 5. FIRST_VALUE / LAST_VALUE / NTH_VALUE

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
SELECT name, dept_id, salary,
       FIRST_VALUE(name) OVER (PARTITION BY dept_id ORDER BY salary DESC) AS top_earner
FROM employees;
```

**Output** – 10 rows

| name | dept_id | salary | top_earner |
|---|---|---|---|
| Anitha | NULL | 50000 | Anitha |
| Arun | 1 | 90000 | Arun |
| Priya | 1 | 75000 | Arun |
| Karthik | 1 | 60000 | Arun |
| Divya | 1 | 60000 | Arun |
| Rahul | 2 | 80000 | Rahul |
| Sneha | 2 | 55000 | Rahul |
| Vijay | 2 | 45000 | Rahul |
| Meena | 3 | 70000 | Meena |
| Suresh | 3 | 40000 | Meena |

## 6. Running total and moving average (frames)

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
</div>

```sql
SELECT name, hire_date, salary,
       SUM(salary) OVER (ORDER BY hire_date) AS running_total,
       AVG(salary) OVER (ORDER BY hire_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS moving_avg_3
FROM employees;
```

**Output** – 10 rows

| name | hire_date | salary | running_total | moving_avg_3 |
|---|---|---|---|---|
| Meena | 2017-06-18 | 70000 | 70000 | 70000 |
| Rahul | 2018-11-05 | 80000 | 150000 | 75000 |
| Arun | 2019-03-10 | 90000 | 240000 | 80000 |
| Priya | 2020-07-01 | 75000 | 315000 | 81666.666667 |
| Karthik | 2021-01-15 | 60000 | 375000 | 75000 |
| Sneha | 2021-09-12 | 55000 | 430000 | 63333.333333 |
| Divya | 2022-05-20 | 60000 | 490000 | 58333.333333 |
| Vijay | 2023-02-01 | 45000 | 535000 | 53333.333333 |
| Suresh | 2023-08-08 | 40000 | 575000 | 48333.333333 |
| Anitha | 2024-01-10 | 50000 | 625000 | 45000 |

Frame words: `UNBOUNDED PRECEDING`, `n PRECEDING`, `CURRENT ROW`, `n FOLLOWING`, `UNBOUNDED FOLLOWING`.
Default frame with ORDER BY = `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`.

## 7. PERCENT_RANK / CUME_DIST
Relative position 0–1. `CUME_DIST()` = fraction of rows ≤ current row.

## GROUP BY vs Window function
| | GROUP BY | Window |
|---|---|---|
| Output rows | one per group | one per input row |
| Can show row detail + aggregate together | No | Yes |
| Where allowed | SELECT, HAVING | SELECT, ORDER BY (not WHERE/HAVING) |

## Practice

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | salary | hire_date | dept_id |
|---|---|---|---|---|
| 1 | Arun | 90000 | 2019-03-10 | 1 |
| 2 | Priya | 75000 | 2020-07-01 | 1 |
| 3 | Karthik | 60000 | 2021-01-15 | 1 |
| 4 | Divya | 60000 | 2022-05-20 | 1 |
| 5 | Rahul | 80000 | 2018-11-05 | 2 |
| 6 | Sneha | 55000 | 2021-09-12 | 2 |
| 7 | Vijay | 45000 | 2023-02-01 | 2 |
| 8 | Meena | 70000 | 2017-06-18 | 3 |
| 9 | Suresh | 40000 | 2023-08-08 | 3 |
| 10 | Anitha | 50000 | 2024-01-10 | NULL |

</div>
</div>

1. Rank employees by salary inside each department → `RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC)`
2. Each employee's salary as % of department total →
   `SELECT name, ROUND(100 * salary / SUM(salary) OVER (PARTITION BY dept_id), 1) AS pct FROM employees;`

   **Output** – 10 rows

   | name | pct |
   |---|---|
   | Anitha | 100 |
   | Arun | 31.6 |
   | Priya | 26.3 |
   | Karthik | 21.1 |
   | Divya | 21.1 |
   | Rahul | 44.4 |
   | Sneha | 30.6 |
   | Vijay | 25 |
   | Meena | 63.6 |
   | Suresh | 36.4 |

3. Remove duplicates keeping the lowest id (see file 20) → `ROW_NUMBER() OVER (PARTITION BY dup_cols ORDER BY id)` then delete where rn > 1.
4. Days between consecutive hires →
   `SELECT name, DATEDIFF(hire_date, LAG(hire_date) OVER (ORDER BY hire_date)) AS gap_days FROM employees;`

   **Output** – 10 rows

   | name | gap_days |
   |---|---|
   | Meena | NULL |
   | Rahul | 505 |
   | Arun | 125 |
   | Priya | 479 |
   | Karthik | 198 |
   | Sneha | 240 |
   | Divya | 250 |
   | Vijay | 257 |
   | Suresh | 188 |
   | Anitha | 155 |
