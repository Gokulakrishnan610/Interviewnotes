# 08 – Built-in Functions (MySQL)

Two kinds:
- **Single-row (scalar)** functions → one output per row (`UPPER`, `ROUND`, `YEAR`…) – this file.
- **Aggregate** functions → one output per group (`SUM`, `COUNT`…) – next file.

## 1. String functions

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

-- initials: "A" for Arun
SELECT name, LEFT(name, 1) AS initial FROM employees;

-- names with more than 5 letters
SELECT name FROM employees WHERE CHAR_LENGTH(name) > 5;   -- Karthik, Suresh, Anitha
```

## 2. Numeric functions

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
SELECT * FROM employees WHERE MOD(emp_id, 2) = 0;     -- even ids
SELECT * FROM employees ORDER BY RAND() LIMIT 1;      -- random employee
```

## 3. Date and time functions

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

-- employees hired in March
SELECT name FROM employees WHERE MONTH(hire_date) = 3;            -- Arun

-- joined in the last 2 years
SELECT name FROM employees WHERE hire_date >= DATE_SUB(CURDATE(), INTERVAL 2 YEAR);

-- pretty format: 10-Mar-2019
SELECT name, DATE_FORMAT(hire_date, '%d-%b-%Y') FROM employees;

-- count hires per year
SELECT YEAR(hire_date) AS yr, COUNT(*) FROM employees GROUP BY yr ORDER BY yr;
```
Format codes: `%Y` 2019, `%y` 19, `%m` 03, `%c` 3, `%M` March, `%b` Mar, `%d` 10, `%W` Sunday, `%H` 24-hr, `%h` 12-hr, `%i` minutes, `%s` seconds, `%p` AM/PM.

## 4. NULL functions

| Function | Meaning | Example |
|---|---|---|
| `IFNULL(x, y)` | y if x is NULL | `IFNULL(dept_id, 0)` |
| `COALESCE(a, b, c…)` | first non-NULL | `COALESCE(phone, email, 'N/A')` |
| `NULLIF(a, b)` | NULL if a = b, else a | `salary / NULLIF(days, 0)` – avoid divide by zero |
| `ISNULL(x)` | 1 if NULL | |

## 5. Conversion and control

```sql
SELECT CAST('123' AS UNSIGNED), CAST(salary AS CHAR), CONVERT('2024-01-10', DATE);
SELECT name, IF(salary >= 60000, 'High', 'Low') AS band FROM employees;
SELECT GREATEST(10, 50, 30), LEAST(10, 50, 30);       -- 50, 10
```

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
