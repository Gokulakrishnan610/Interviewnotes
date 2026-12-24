# 06 – SELECT and WHERE

## 1. SELECT basics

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
SELECT * FROM employees;                         -- all columns (avoid in real code)
```

**Output** – 10 rows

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

```sql
SELECT name, salary FROM employees;              -- chosen columns
```

**Output** – 10 rows

| name | salary |
|---|---|
| Arun | 90000 |
| Priya | 75000 |
| Karthik | 60000 |
| Divya | 60000 |
| Rahul | 80000 |
| Sneha | 55000 |
| Vijay | 45000 |
| Meena | 70000 |
| Suresh | 40000 |
| Anitha | 50000 |

```sql
SELECT name, salary * 12 AS annual_salary FROM employees;   -- expression + alias
```

**Output** – 10 rows

| name | annual_salary |
|---|---|
| Arun | 1080000 |
| Priya | 900000 |
| Karthik | 720000 |
| Divya | 720000 |
| Rahul | 960000 |
| Sneha | 660000 |
| Vijay | 540000 |
| Meena | 840000 |
| Suresh | 480000 |
| Anitha | 600000 |

```sql
SELECT name AS "Employee Name" FROM employees;   -- alias with space
```

**Output** – 10 rows

| Employee Name |
|---|
| Arun |
| Priya |
| Karthik |
| Divya |
| Rahul |
| Sneha |
| Vijay |
| Meena |
| Suresh |
| Anitha |

```sql
SELECT e.name FROM employees e;                  -- table alias
```

**Output** – 10 rows

| name |
|---|
| Arun |
| Priya |
| Karthik |
| Divya |
| Rahul |
| Sneha |
| Vijay |
| Meena |
| Suresh |
| Anitha |

```sql
SELECT 2 + 3, NOW(), UPPER('sql');               -- SELECT without a table
```

**Output** (if run on 2026-12-25)

| 2 + 3 | NOW() | UPPER('sql') |
|---|---|---|
| 5 | 2026-12-25 10:00:00 | SQL |

Full skeleton of a SELECT (you will learn each part):
```sql
SELECT   columns / expressions
FROM     table
JOIN     other_table ON condition
WHERE    row filter
GROUP BY columns
HAVING   group filter
ORDER BY columns
LIMIT    n OFFSET m;
```

## 2. WHERE – filter rows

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

### Comparison operators
| Operator | Meaning |
|---|---|
| `=` | equal |
| `!=` or `<>` | not equal |
| `>` `<` `>=` `<=` | greater / less |

```sql
SELECT name, salary FROM employees WHERE salary > 60000;
```

**Output** – 4 rows

| name | salary |
|---|---|
| Arun | 90000 |
| Priya | 75000 |
| Rahul | 80000 |
| Meena | 70000 |

### Logical operators: AND, OR, NOT
```sql
SELECT name FROM employees WHERE dept_id = 1 AND salary >= 75000;
```

**Output** – 2 rows

| name |
|---|
| Arun |
| Priya |

```sql
SELECT name FROM employees WHERE dept_id = 3 OR salary > 85000;
```

**Output** – 3 rows

| name |
|---|
| Arun |
| Meena |
| Suresh |

```sql
SELECT name FROM employees WHERE NOT dept_id = 1;                   -- not Engineering (NULL row excluded!)
```

**Output** – 5 rows

| name |
|---|
| Rahul |
| Sneha |
| Vijay |
| Meena |
| Suresh |

**Precedence:** `NOT` > `AND` > `OR`. Use brackets:
```sql
-- female employees of dept 1 or 2
SELECT name FROM employees WHERE gender = 'F' AND (dept_id = 1 OR dept_id = 2);
```

**Output** – 3 rows

| name |
|---|
| Priya |
| Divya |
| Sneha |

### IN / NOT IN
```sql
SELECT name FROM employees WHERE dept_id IN (1, 3);
```

**Output** – 6 rows

| name |
|---|
| Arun |
| Priya |
| Karthik |
| Divya |
| Meena |
| Suresh |

⚠️ `NOT IN` with a list containing NULL returns **nothing** (see file 13).

### BETWEEN (inclusive on both ends)
```sql
SELECT name, salary FROM employees WHERE salary BETWEEN 50000 AND 70000;
```

**Output** – 5 rows

| name | salary |
|---|---|
| Karthik | 60000 |
| Divya | 60000 |
| Sneha | 55000 |
| Meena | 70000 |
| Anitha | 50000 |

```sql
SELECT name FROM employees WHERE hire_date BETWEEN '2021-01-01' AND '2021-12-31';
```

**Output** – 2 rows

| name |
|---|
| Karthik |
| Sneha |

### LIKE – pattern match
| Wildcard | Meaning |
|---|---|
| `%` | any number of characters (0 or more) |
| `_` | exactly one character |

```sql
SELECT name FROM employees WHERE name LIKE 'S%';     -- starts with S: Sneha, Suresh
```

**Output** – 2 rows

| name |
|---|
| Sneha |
| Suresh |

```sql
SELECT name FROM employees WHERE name LIKE '%a';     -- ends with a: Priya, Divya, Sneha, Meena, Anitha
```

**Output** – 5 rows

| name |
|---|
| Priya |
| Divya |
| Sneha |
| Meena |
| Anitha |

```sql
SELECT name FROM employees WHERE name LIKE '%ar%';   -- contains "ar": Arun, Karthik
```

**Output** – 2 rows

| name |
|---|
| Arun |
| Karthik |

```sql
SELECT name FROM employees WHERE name LIKE '_a%';    -- 2nd letter a: Karthik, Rahul
```

**Output** – 2 rows

| name |
|---|
| Karthik |
| Rahul |

```sql
SELECT name FROM employees WHERE name LIKE '_____';  -- exactly 5 letters: Priya, Divya, Rahul, Sneha, Vijay, Meena
```

**Output** – 6 rows

| name |
|---|
| Priya |
| Divya |
| Rahul |
| Sneha |
| Vijay |
| Meena |

```sql
SELECT email FROM employees WHERE email LIKE '%\_%'; -- contains a real underscore (escape with \)
```

**Output:** no rows (nothing matches).

In MySQL, LIKE is **case-insensitive** with the default collation. For regex use `REGEXP`:
```sql
SELECT name FROM employees WHERE name REGEXP '^[AEIOU]';   -- starts with a vowel: Arun, Anitha
```

**Output** – 2 rows

| name |
|---|
| Arun |
| Anitha |

### IS NULL / IS NOT NULL
```sql
SELECT name FROM employees WHERE dept_id IS NULL;
```

**Output**

| name |
|---|
| Anitha |

```sql
SELECT name FROM employees WHERE manager_id IS NULL;   -- Arun, Rahul, Meena, Anitha (top managers + Anitha)
```

**Output** – 4 rows

| name |
|---|
| Arun |
| Rahul |
| Meena |
| Anitha |

⚠️ `WHERE dept_id = NULL` **never** works (NULL is unknown). Always use `IS NULL`.

### Dates in WHERE
```sql
SELECT name FROM employees WHERE YEAR(hire_date) = 2023;
```

**Output** – 2 rows

| name |
|---|
| Vijay |
| Suresh |

```sql
SELECT name FROM employees WHERE hire_date >= '2023-01-01';       -- Vijay, Suresh, Anitha (index-friendly)
```

**Output** – 3 rows

| name |
|---|
| Vijay |
| Suresh |
| Anitha |

## Practice

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | salary | dept_id | manager_id |
|---|---|---|---|---|
| 1 | Arun | 90000 | 1 | NULL |
| 2 | Priya | 75000 | 1 | 1 |
| 3 | Karthik | 60000 | 1 | 1 |
| 4 | Divya | 60000 | 1 | 2 |
| 5 | Rahul | 80000 | 2 | NULL |
| 6 | Sneha | 55000 | 2 | 5 |
| 7 | Vijay | 45000 | 2 | 5 |
| 8 | Meena | 70000 | 3 | NULL |
| 9 | Suresh | 40000 | 3 | 8 |
| 10 | Anitha | 50000 | NULL | NULL |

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

1. Employees in dept 2 earning less than 60000 → `SELECT name FROM employees WHERE dept_id = 2 AND salary < 60000;`

   **Output** – 2 rows

   | name |
   |---|
   | Sneha |
   | Vijay |

2. Names containing 'i' → `SELECT name FROM employees WHERE name LIKE '%i%';`

   **Output** – 5 rows

   | name |
   |---|
   | Priya |
   | Karthik |
   | Divya |
   | Vijay |
   | Anitha |

3. Employees who have a manager → `SELECT name FROM employees WHERE manager_id IS NOT NULL;`

   **Output** – 6 rows

   | name |
   |---|
   | Priya |
   | Karthik |
   | Divya |
   | Sneha |
   | Vijay |
   | Suresh |

4. Projects with budget between 1 and 3 lakh → `SELECT project_name FROM projects WHERE budget BETWEEN 100000 AND 300000;`

   **Output** – 4 rows

   | project_name |
   |---|
   | Mobile App |
   | Sales Portal |
   | Hiring Tool |
   | Chatbot |

5. Departments in Chennai or Mumbai → `SELECT dept_name FROM departments WHERE location IN ('Chennai', 'Mumbai');`

   **Output** – 3 rows

   | dept_name |
   |---|
   | Engineering |
   | Sales |
   | HR |
