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
```sql
SELECT name, dept_id, salary,
       AVG(salary) OVER (PARTITION BY dept_id) AS dept_avg,
       salary - AVG(salary) OVER (PARTITION BY dept_id) AS diff,
       SUM(salary) OVER () AS company_total
FROM employees;
```
| name | dept_id | salary | dept_avg | diff | company_total |
|---|---|---|---|---|---|
| Anitha | NULL | 50000 | 50000 | 0 | 625000 |
| Arun | 1 | 90000 | 71250 | 18750 | 625000 |
| Priya | 1 | 75000 | 71250 | 3750 | 625000 |
| Karthik | 1 | 60000 | 71250 | -11250 | 625000 |
| Divya | 1 | 60000 | 71250 | -11250 | 625000 |
| Rahul | 2 | 80000 | 60000 | 20000 | 625000 |
| … | | | | | |

## 2. Ranking: ROW_NUMBER, RANK, DENSE_RANK
```sql
SELECT name, salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC) AS row_num,
       RANK()       OVER (ORDER BY salary DESC) AS rnk,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS dense_rnk
FROM employees;
```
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
```sql
SELECT name, salary, NTILE(4) OVER (ORDER BY salary DESC) AS quartile FROM employees;
```

## 4. LAG and LEAD – look at previous / next row
```sql
SELECT name, hire_date, salary,
       LAG(salary)  OVER (ORDER BY hire_date) AS prev_hire_salary,
       LEAD(name)   OVER (ORDER BY hire_date) AS next_hired
FROM employees;
```
| name | hire_date | salary | prev_hire_salary | next_hired |
|---|---|---|---|---|
| Meena | 2017-06-18 | 70000 | NULL | Rahul |
| Rahul | 2018-11-05 | 80000 | 70000 | Arun |
| Arun | 2019-03-10 | 90000 | 80000 | Priya |
| … | | | | |
| Anitha | 2024-01-10 | 50000 | 40000 | NULL |

`LAG(col, n, default)` → n rows back, default instead of NULL. Use for month-over-month growth,
gaps between events, comparing with previous value.

## 5. FIRST_VALUE / LAST_VALUE / NTH_VALUE
```sql
SELECT name, dept_id, salary,
       FIRST_VALUE(name) OVER (PARTITION BY dept_id ORDER BY salary DESC) AS top_earner
FROM employees;
```

## 6. Running total and moving average (frames)
```sql
SELECT name, hire_date, salary,
       SUM(salary) OVER (ORDER BY hire_date) AS running_total,
       AVG(salary) OVER (ORDER BY hire_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS moving_avg_3
FROM employees;
```
| name | hire_date | salary | running_total |
|---|---|---|---|
| Meena | 2017-06-18 | 70000 | 70000 |
| Rahul | 2018-11-05 | 80000 | 150000 |
| Arun | 2019-03-10 | 90000 | 240000 |
| Priya | 2020-07-01 | 75000 | 315000 |
| Karthik | 2021-01-15 | 60000 | 375000 |
| Sneha | 2021-09-12 | 55000 | 430000 |
| Divya | 2022-05-20 | 60000 | 490000 |
| Vijay | 2023-02-01 | 45000 | 535000 |
| Suresh | 2023-08-08 | 40000 | 575000 |
| Anitha | 2024-01-10 | 50000 | 625000 |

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
1. Rank employees by salary inside each department → `RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC)`
2. Each employee's salary as % of department total →
   `SELECT name, ROUND(100 * salary / SUM(salary) OVER (PARTITION BY dept_id), 1) AS pct FROM employees;`
3. Remove duplicates keeping the lowest id (see file 20) → `ROW_NUMBER() OVER (PARTITION BY dup_cols ORDER BY id)` then delete where rn > 1.
4. Days between consecutive hires →
   `SELECT name, DATEDIFF(hire_date, LAG(hire_date) OVER (ORDER BY hire_date)) AS gap_days FROM employees;`
