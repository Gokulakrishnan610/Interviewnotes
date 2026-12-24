# 13 – CASE expressions and NULL handling

## 1. CASE – if/else inside SQL

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | gender | salary | dept_id | manager_id |
|---|---|---|---|---|---|
| 1 | Arun | M | 90000 | 1 | NULL |
| 2 | Priya | F | 75000 | 1 | 1 |
| 3 | Karthik | M | 60000 | 1 | 1 |
| 4 | Divya | F | 60000 | 1 | 2 |
| 5 | Rahul | M | 80000 | 2 | NULL |
| 6 | Sneha | F | 55000 | 2 | 5 |
| 7 | Vijay | M | 45000 | 2 | 5 |
| 8 | Meena | F | 70000 | 3 | NULL |
| 9 | Suresh | M | 40000 | 3 | 8 |
| 10 | Anitha | F | 50000 | NULL | NULL |

</div>
</div>

### Searched CASE (conditions)
```sql
SELECT name, salary,
       CASE
           WHEN salary >= 80000 THEN 'High'
           WHEN salary >= 55000 THEN 'Medium'
           ELSE 'Low'
       END AS salary_band
FROM employees;
```

**Output** – 10 rows

| name | salary | salary_band |
|---|---|---|
| Arun | 90000 | High |
| Priya | 75000 | Medium |
| Karthik | 60000 | Medium |
| Divya | 60000 | Medium |
| Rahul | 80000 | High |
| Sneha | 55000 | Medium |
| Vijay | 45000 | Low |
| Meena | 70000 | Medium |
| Suresh | 40000 | Low |
| Anitha | 50000 | Low |

The **first** true WHEN wins. No ELSE and no match → NULL.

### Simple CASE (value matching)
```sql
SELECT name,
       CASE gender WHEN 'M' THEN 'Male' WHEN 'F' THEN 'Female' ELSE 'Unknown' END AS gender_text
FROM employees;
```

**Output** – 10 rows

| name | gender_text |
|---|---|
| Arun | Male |
| Priya | Female |
| Karthik | Male |
| Divya | Female |
| Rahul | Male |
| Sneha | Female |
| Vijay | Male |
| Meena | Female |
| Suresh | Male |
| Anitha | Female |

### CASE inside aggregates – pivot / conditional count
```sql
SELECT
    SUM(CASE WHEN gender = 'M' THEN 1 ELSE 0 END) AS male_count,
    SUM(CASE WHEN gender = 'F' THEN 1 ELSE 0 END) AS female_count
FROM employees;
```

**Output**

| male_count | female_count |
|---|---|
| 5 | 5 |

```sql
-- rows → columns: male and female count per department
SELECT dept_id,
       SUM(CASE WHEN gender = 'M' THEN 1 ELSE 0 END) AS male,
       SUM(CASE WHEN gender = 'F' THEN 1 ELSE 0 END) AS female
FROM employees
GROUP BY dept_id;
```

**Output** – 4 rows

| dept_id | male | female |
|---|---|---|
| NULL | 0 | 1 |
| 1 | 2 | 2 |
| 2 | 2 | 1 |
| 3 | 1 | 1 |

### CASE in ORDER BY and UPDATE
```sql
SELECT name, dept_id FROM employees
ORDER BY CASE WHEN dept_id IS NULL THEN 1 ELSE 0 END, dept_id;   -- NULLs last
```

**Output** – 10 rows

| name | dept_id |
|---|---|
| Arun | 1 |
| Priya | 1 |
| Karthik | 1 |
| Divya | 1 |
| Rahul | 2 |
| Sneha | 2 |
| Vijay | 2 |
| Meena | 3 |
| Suresh | 3 |
| Anitha | NULL |

```sql
-- swap gender values in one statement (classic question)
UPDATE employees SET gender = CASE gender WHEN 'M' THEN 'F' ELSE 'M' END;
```

<div class="io">
<div>

**`employees` before**

| emp_id | name | gender |
|---|---|---|
| 1 | Arun | M |
| 2 | Priya | F |
| 3 | Karthik | M |
| 4 | Divya | F |
| 5 | Rahul | M |
| 6 | Sneha | F |
| 7 | Vijay | M |
| 8 | Meena | F |
| 9 | Suresh | M |
| 10 | Anitha | F |

</div>
<div>

**`employees` after**

| emp_id | name | gender |
|---|---|---|
| 1 | Arun | F |
| 2 | Priya | M |
| 3 | Karthik | F |
| 4 | Divya | M |
| 5 | Rahul | F |
| 6 | Sneha | M |
| 7 | Vijay | F |
| 8 | Meena | M |
| 9 | Suresh | F |
| 10 | Anitha | M |

</div>
</div>

### IF() – MySQL shortcut for two choices
```sql
SELECT name, IF(manager_id IS NULL, 'Top level', 'Has manager') FROM employees;
```

**Output** – 10 rows

| name | IF(manager_id IS NULL, 'Top level', 'Has manager') |
|---|---|
| Arun | Top level |
| Priya | Has manager |
| Karthik | Has manager |
| Divya | Has manager |
| Rahul | Top level |
| Sneha | Has manager |
| Vijay | Has manager |
| Meena | Top level |
| Suresh | Has manager |
| Anitha | Top level |

## 2. NULL – "unknown / missing", not zero, not empty string

<div class="io">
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

### The rules
| Expression | Result | Why |
|---|---|---|
| `NULL = NULL` | NULL (not TRUE) | unknown = unknown is unknown |
| `NULL <> 5` | NULL | |
| `NULL + 10` | NULL | any math with NULL → NULL |
| `CONCAT('a', NULL)` | NULL | (use `CONCAT_WS` which skips NULLs) |
| `NULL IS NULL` | TRUE | correct way to test |
| `NULL AND FALSE` | FALSE | |
| `NULL OR TRUE` | TRUE | |
| `NULL AND TRUE` | NULL | |

WHERE keeps a row **only if the condition is TRUE** – NULL (unknown) is treated like FALSE.

### NULL in different clauses
| Clause | Behaviour |
|---|---|
| `WHERE col = NULL` | never matches – use `IS NULL` |
| `COUNT(*)` | counts NULL rows |
| `COUNT(col)`, `SUM`, `AVG`… | ignore NULLs |
| `GROUP BY` | all NULLs form one group |
| `ORDER BY ASC` | NULLs first (MySQL) |
| `DISTINCT` | all NULLs treated as one value |
| `UNIQUE` constraint | many NULLs allowed |
| `JOIN ... ON a = b` | NULL never matches NULL |

### The NOT IN trap
```sql
SELECT name FROM employees WHERE dept_id NOT IN (1, 2, NULL);
-- returns NOTHING – because "3 <> NULL" is unknown, so the whole check is unknown
```

**Output:** no rows (nothing matches).

Fix: filter NULLs in the subquery or use NOT EXISTS.

### AVG with NULLs
If salaries are 100, NULL, 200 → `AVG` = 150 (NULL skipped), **not** 100.
To count NULL as 0: `AVG(IFNULL(col, 0))`.

### Replacing NULLs
```sql
SELECT name, IFNULL(dept_id, 0)          FROM employees;
```

**Output** – 10 rows

| name | IFNULL(dept_id, 0) |
|---|---|
| Arun | 1 |
| Priya | 1 |
| Karthik | 1 |
| Divya | 1 |
| Rahul | 2 |
| Sneha | 2 |
| Vijay | 2 |
| Meena | 3 |
| Suresh | 3 |
| Anitha | 0 |

```sql
SELECT name, COALESCE(manager_id, 'None') FROM employees;   -- first non-NULL
```

**Output** – 10 rows

| name | COALESCE(manager_id, 'None') |
|---|---|
| Arun | None |
| Priya | 1 |
| Karthik | 1 |
| Divya | 2 |
| Rahul | None |
| Sneha | 5 |
| Vijay | 5 |
| Meena | None |
| Suresh | 8 |
| Anitha | None |

```sql
SELECT 100 / NULLIF(0, 0);                                  -- NULL instead of divide-by-zero
```

**Output**

| 100 / NULLIF(0, 0) |
|---|
| NULL |

### NULL-safe equal `<=>` (MySQL)
```sql
SELECT NULL <=> NULL;
```

**Output**

| NULL <=> NULL |
|---|
| 1 |

```sql
SELECT 5 <=> NULL;
```

**Output**

| 5 <=> NULL |
|---|
| 0 |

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

1. Show "Experienced" if hired before 2020 else "Fresher".
   ```sql
   SELECT name, CASE WHEN hire_date < '2020-01-01' THEN 'Experienced' ELSE 'Fresher' END FROM employees;
   ```

   **Output** – 10 rows

   | name | CASE WHEN hire_date < '2020-01-01' THEN 'Experienced' ELSE 'Fresher' END |
   |---|---|
   | Arun | Experienced |
   | Priya | Fresher |
   | Karthik | Fresher |
   | Divya | Fresher |
   | Rahul | Experienced |
   | Sneha | Fresher |
   | Vijay | Fresher |
   | Meena | Experienced |
   | Suresh | Fresher |
   | Anitha | Fresher |

2. Count employees per band (High / Medium / Low).
   ```sql
   SELECT CASE WHEN salary >= 80000 THEN 'High' WHEN salary >= 55000 THEN 'Medium' ELSE 'Low' END AS band,
          COUNT(*)
   FROM employees GROUP BY band;
   ```

   **Output** – 3 rows

   | band | COUNT(\*) |
   |---|---|
   | High | 2 |
   | Medium | 5 |
   | Low | 3 |

3. Total salary of Engineering and Sales as two columns in one row.
   ```sql
   SELECT SUM(CASE WHEN dept_id = 1 THEN salary END) AS eng,
          SUM(CASE WHEN dept_id = 2 THEN salary END) AS sales
   FROM employees;
   ```

   **Output**

   | eng | sales |
   |---|---|
   | 285000 | 180000 |
