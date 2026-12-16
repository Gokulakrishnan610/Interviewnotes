# 13 – CASE expressions and NULL handling

## 1. CASE – if/else inside SQL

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

### CASE inside aggregates – pivot / conditional count
```sql
SELECT
    SUM(CASE WHEN gender = 'M' THEN 1 ELSE 0 END) AS male_count,
    SUM(CASE WHEN gender = 'F' THEN 1 ELSE 0 END) AS female_count
FROM employees;
-- 5, 5

-- rows → columns: male and female count per department
SELECT dept_id,
       SUM(CASE WHEN gender = 'M' THEN 1 ELSE 0 END) AS male,
       SUM(CASE WHEN gender = 'F' THEN 1 ELSE 0 END) AS female
FROM employees
GROUP BY dept_id;
```

### CASE in ORDER BY and UPDATE
```sql
SELECT name, dept_id FROM employees
ORDER BY CASE WHEN dept_id IS NULL THEN 1 ELSE 0 END, dept_id;   -- NULLs last

-- swap gender values in one statement (classic question)
UPDATE employees SET gender = CASE gender WHEN 'M' THEN 'F' ELSE 'M' END;
```

### IF() – MySQL shortcut for two choices
```sql
SELECT name, IF(manager_id IS NULL, 'Top level', 'Has manager') FROM employees;
```

## 2. NULL – "unknown / missing", not zero, not empty string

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
Fix: filter NULLs in the subquery or use NOT EXISTS.

### AVG with NULLs
If salaries are 100, NULL, 200 → `AVG` = 150 (NULL skipped), **not** 100.
To count NULL as 0: `AVG(IFNULL(col, 0))`.

### Replacing NULLs
```sql
SELECT name, IFNULL(dept_id, 0)          FROM employees;
SELECT name, COALESCE(manager_id, 'None') FROM employees;   -- first non-NULL
SELECT 100 / NULLIF(0, 0);                                  -- NULL instead of divide-by-zero
```

### NULL-safe equal `<=>` (MySQL)
```sql
SELECT NULL <=> NULL;    -- 1
SELECT 5 <=> NULL;       -- 0
```

## Practice
1. Show "Experienced" if hired before 2020 else "Fresher".
   ```sql
   SELECT name, CASE WHEN hire_date < '2020-01-01' THEN 'Experienced' ELSE 'Fresher' END FROM employees;
   -- Experienced: Arun, Rahul, Meena
   ```
2. Count employees per band (High / Medium / Low).
   ```sql
   SELECT CASE WHEN salary >= 80000 THEN 'High' WHEN salary >= 55000 THEN 'Medium' ELSE 'Low' END AS band,
          COUNT(*)
   FROM employees GROUP BY band;
   -- High 2, Medium 5, Low 3
   ```
3. Total salary of Engineering and Sales as two columns in one row.
   ```sql
   SELECT SUM(CASE WHEN dept_id = 1 THEN salary END) AS eng,
          SUM(CASE WHEN dept_id = 2 THEN salary END) AS sales
   FROM employees;
   -- 285000, 180000
   ```
