# 08 – Built-in Functions (MySQL)

Two kinds:
- **Single-row (scalar)** functions → one output per row (`UPPER`, `ROUND`, `YEAR`…) – this file.
- **Aggregate** functions → one output per group (`SUM`, `COUNT`…) – next file.

## 1. String functions

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | email |
|---|---|---|
| 1 | Arun | arun@company.com |
| 2 | Priya | priya@company.com |
| 3 | Karthik | karthik@company.com |
| 4 | Divya | divya@company.com |
| 5 | Rahul | rahul@company.com |
| 6 | Sneha | sneha@company.com |
| 7 | Vijay | vijay@company.com |
| 8 | Meena | meena@company.com |
| 9 | Suresh | suresh@company.com |
| 10 | Anitha | anitha@company.com |

</div>
</div>

| Function | Example | Result |
|---|---|---|
| `UPPER(s)` / `LOWER(s)` | `UPPER('arun')` | `ARUN` |
| `LENGTH(s)` | `LENGTH('Arun')` | `4` (bytes) |
| `CHAR_LENGTH(s)` | `CHAR_LENGTH('தமிழ்')` | characters (use for Unicode) |
| `CONCAT(a, b, ...)` | `CONCAT('Arun', ' ', 'K')` | `Arun K` |
| `CONCAT_WS(sep, ...)` | `CONCAT_WS('-', '2024', '01', '10')` | `2024-01-10` |
| `SUBSTRING(s, start, len)` | `SUBSTRING('Karthik', 1, 4)` | `Kart` (index starts at **1**) |
| `LEFT(s, n)` / `RIGHT(s, n)` | `LEFT('Karthik', 3)` | `Kar` |
| `TRIM(s)` / `LTRIM` / `RTRIM` | `TRIM('  hi  ')` | `hi` |
| `REPLACE(s, from, to)` | `REPLACE('a@company.com', 'company', 'zoho')` | `a@zoho.com` |
| `INSTR(s, sub)` / `LOCATE(sub, s)` | `INSTR('arun@company.com', '@')` | `5` |
| `REVERSE(s)` | `REVERSE('abc')` | `cba` |
| `LPAD(s, n, p)` / `RPAD` | `LPAD('7', 3, '0')` | `007` |
| `REPEAT(s, n)` | `REPEAT('*', 3)` | `***` |
| `SUBSTRING_INDEX(s, delim, n)` | `SUBSTRING_INDEX('arun@company.com', '@', -1)` | `company.com` |

```sql
-- email domain and username
SELECT email,
       SUBSTRING_INDEX(email, '@', 1)  AS username,
       SUBSTRING_INDEX(email, '@', -1) AS domain
FROM employees;
```

**Output** – 10 rows

| email | username | domain |
|---|---|---|
| anitha@company.com | anitha | company.com |
| arun@company.com | arun | company.com |
| divya@company.com | divya | company.com |
| karthik@company.com | karthik | company.com |
| meena@company.com | meena | company.com |
| priya@company.com | priya | company.com |
| rahul@company.com | rahul | company.com |
| sneha@company.com | sneha | company.com |
| suresh@company.com | suresh | company.com |
| vijay@company.com | vijay | company.com |

```sql
-- initials: "A" for Arun
SELECT name, LEFT(name, 1) AS initial FROM employees;
```

**Output** – 10 rows

| name | initial |
|---|---|
| Arun | A |
| Priya | P |
| Karthik | K |
| Divya | D |
| Rahul | R |
| Sneha | S |
| Vijay | V |
| Meena | M |
| Suresh | S |
| Anitha | A |

```sql
-- names with more than 5 letters
SELECT name FROM employees WHERE CHAR_LENGTH(name) > 5;
```

**Output** – 3 rows

| name |
|---|
| Karthik |
| Suresh |
| Anitha |

## 2. Numeric functions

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

| Function | Example | Result |
|---|---|---|
| `ROUND(x, d)` | `ROUND(123.456, 2)` | `123.46` |
| `ROUND(x, -2)` | `ROUND(1234, -2)` | `1200` |
| `CEIL(x)` / `CEILING` | `CEIL(4.1)` | `5` |
| `FLOOR(x)` | `FLOOR(4.9)` | `4` |
| `TRUNCATE(x, d)` | `TRUNCATE(4.789, 1)` | `4.7` (cut, no rounding) |
| `ABS(x)` | `ABS(-5)` | `5` |
| `MOD(a, b)` or `a % b` | `MOD(10, 3)` | `1` |
| `POWER(a, b)` / `SQRT(x)` | `POWER(2, 3)` | `8` |
| `RAND()` | | random 0..1 |
| `a DIV b` | `7 DIV 2` | `3` (integer division) |

```sql
SELECT name, ROUND(salary / 12, 2) AS monthly FROM employees;
```

**Output** – 10 rows

| name | monthly |
|---|---|
| Arun | 7500 |
| Priya | 6250 |
| Karthik | 5000 |
| Divya | 5000 |
| Rahul | 6666.67 |
| Sneha | 4583.33 |
| Vijay | 3750 |
| Meena | 5833.33 |
| Suresh | 3333.33 |
| Anitha | 4166.67 |

```sql
SELECT * FROM employees WHERE MOD(emp_id, 2) = 0;     -- even ids
```

**Output** – 5 rows

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 2 | Priya | priya@company.com | F | 75000 | 2020-07-01 | 1 | 1 |
| 4 | Divya | divya@company.com | F | 60000 | 2022-05-20 | 1 | 2 |
| 6 | Sneha | sneha@company.com | F | 55000 | 2021-09-12 | 2 | 5 |
| 8 | Meena | meena@company.com | F | 70000 | 2017-06-18 | 3 | NULL |
| 10 | Anitha | anitha@company.com | F | 50000 | 2024-01-10 | NULL | NULL |

```sql
SELECT * FROM employees ORDER BY RAND() LIMIT 1;      -- random employee
```

**Output** (one possible result, it is random)

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 1 | Arun | arun@company.com | M | 90000 | 2019-03-10 | 1 | NULL |

## 3. Date and time functions

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | hire_date |
|---|---|---|
| 1 | Arun | 2019-03-10 |
| 2 | Priya | 2020-07-01 |
| 3 | Karthik | 2021-01-15 |
| 4 | Divya | 2022-05-20 |
| 5 | Rahul | 2018-11-05 |
| 6 | Sneha | 2021-09-12 |
| 7 | Vijay | 2023-02-01 |
| 8 | Meena | 2017-06-18 |
| 9 | Suresh | 2023-08-08 |
| 10 | Anitha | 2024-01-10 |

</div>
</div>

| Function | Result |
|---|---|
| `NOW()` / `CURRENT_TIMESTAMP` | current date + time |
| `CURDATE()` / `CURRENT_DATE` | today's date |
| `CURTIME()` | current time |
| `YEAR(d)`, `MONTH(d)`, `DAY(d)` | parts |
| `MONTHNAME(d)`, `DAYNAME(d)` | `'March'`, `'Sunday'` |
| `DAYOFWEEK(d)` | 1 = Sunday … 7 = Saturday |
| `QUARTER(d)`, `WEEK(d)` | quarter, week number |
| `DATE_ADD(d, INTERVAL 10 DAY)` | add (DAY / MONTH / YEAR / HOUR …) |
| `DATE_SUB(d, INTERVAL 1 MONTH)` | subtract |
| `DATEDIFF(d1, d2)` | days between (d1 − d2) |
| `TIMESTAMPDIFF(YEAR, d1, d2)` | difference in any unit |
| `DATE_FORMAT(d, '%d-%m-%Y')` | format a date |
| `STR_TO_DATE('10-03-2019', '%d-%m-%Y')` | text → date |
| `LAST_DAY(d)` | last day of that month |
| `DATE(dt)` | date part of a datetime |

```sql
-- experience in years
SELECT name, TIMESTAMPDIFF(YEAR, hire_date, CURDATE()) AS years_worked FROM employees;
```

**Output** (if run on 2026-12-25) – 10 rows

| name | years_worked |
|---|---|
| Arun | 7 |
| Priya | 6 |
| Karthik | 5 |
| Divya | 4 |
| Rahul | 8 |
| Sneha | 5 |
| Vijay | 3 |
| Meena | 9 |
| Suresh | 3 |
| Anitha | 2 |

```sql
-- employees hired in March
SELECT name FROM employees WHERE MONTH(hire_date) = 3;
```

**Output**

| name |
|---|
| Arun |

```sql
-- joined in the last 3 years
SELECT name FROM employees WHERE hire_date >= DATE_SUB(CURDATE(), INTERVAL 3 YEAR);
```

**Output** (if run on 2026-12-25)

| name |
|---|
| Anitha |

```sql
-- pretty format: 10-Mar-2019
SELECT name, DATE_FORMAT(hire_date, '%d-%b-%Y') FROM employees;
```

**Output** – 10 rows

| name | DATE_FORMAT(hire_date, '%d-%b-%Y') |
|---|---|
| Arun | 10-Mar-2019 |
| Priya | 01-Jul-2020 |
| Karthik | 15-Jan-2021 |
| Divya | 20-May-2022 |
| Rahul | 05-Nov-2018 |
| Sneha | 12-Sep-2021 |
| Vijay | 01-Feb-2023 |
| Meena | 18-Jun-2017 |
| Suresh | 08-Aug-2023 |
| Anitha | 10-Jan-2024 |

```sql
-- count hires per year
SELECT YEAR(hire_date) AS yr, COUNT(*) FROM employees GROUP BY yr ORDER BY yr;
```

**Output** – 8 rows

| yr | COUNT(\*) |
|---|---|
| 2017 | 1 |
| 2018 | 1 |
| 2019 | 1 |
| 2020 | 1 |
| 2021 | 2 |
| 2022 | 1 |
| 2023 | 2 |
| 2024 | 1 |

Format codes: `%Y` 2019, `%y` 19, `%m` 03, `%c` 3, `%M` March, `%b` Mar, `%d` 10, `%W` Sunday, `%H` 24-hr, `%h` 12-hr, `%i` minutes, `%s` seconds, `%p` AM/PM.

## 4. NULL functions

| Function | Meaning | Example |
|---|---|---|
| `IFNULL(x, y)` | y if x is NULL | `IFNULL(dept_id, 0)` |
| `COALESCE(a, b, c…)` | first non-NULL | `COALESCE(phone, email, 'N/A')` |
| `NULLIF(a, b)` | NULL if a = b, else a | `salary / NULLIF(days, 0)` – avoid divide by zero |
| `ISNULL(x)` | 1 if NULL | |

## 5. Conversion and control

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
SELECT CAST('123' AS UNSIGNED), CAST(90000 AS CHAR), CONVERT('2024-01-10', DATE);
```

**Output**

| CAST('123' AS UNSIGNED) | CAST(90000 AS CHAR) | CONVERT('2024-01-10', DATE) |
|---|---|---|
| 123 | 90000 | 2024-01-10 |

```sql
SELECT name, IF(salary >= 60000, 'High', 'Low') AS band FROM employees;
```

**Output** – 10 rows

| name | band |
|---|---|
| Arun | High |
| Priya | High |
| Karthik | High |
| Divya | High |
| Rahul | High |
| Sneha | Low |
| Vijay | Low |
| Meena | High |
| Suresh | Low |
| Anitha | Low |

```sql
SELECT GREATEST(10, 50, 30), LEAST(10, 50, 30);
```

**Output**

| GREATEST(10, 50, 30) | LEAST(10, 50, 30) |
|---|---|
| 50 | 10 |

## Practice
1. Show names in uppercase with their name length.
   `SELECT UPPER(name), CHAR_LENGTH(name) FROM employees;`
2. Employees who joined on a weekend.
   `SELECT name, DAYNAME(hire_date) FROM employees WHERE DAYOFWEEK(hire_date) IN (1, 7);`
3. Salary after a 7.5% hike, rounded to nearest rupee.
   `SELECT name, ROUND(salary * 1.075) FROM employees;`
4. Show dept_id, or the text 'No Dept' when NULL.
   `SELECT name, COALESCE(CAST(dept_id AS CHAR), 'No Dept') FROM employees;`
5. Months since joining.
   `SELECT name, TIMESTAMPDIFF(MONTH, hire_date, CURDATE()) FROM employees;`
