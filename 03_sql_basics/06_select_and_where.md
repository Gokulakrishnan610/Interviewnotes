# 06 – SELECT and WHERE

## 1. SELECT basics

```sql
SELECT * FROM employees;                         -- all columns (avoid in real code)
SELECT name, salary FROM employees;              -- chosen columns
SELECT name, salary * 12 AS annual_salary FROM employees;   -- expression + alias
SELECT name AS "Employee Name" FROM employees;   -- alias with space
SELECT e.name FROM employees e;                  -- table alias
SELECT 2 + 3, NOW(), UPPER('sql');               -- SELECT without a table
```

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

### Comparison operators
| Operator | Meaning |
|---|---|
| `=` | equal |
| `!=` or `<>` | not equal |
| `>` `<` `>=` `<=` | greater / less |

```sql
SELECT name, salary FROM employees WHERE salary > 60000;
```
| name | salary |
|---|---|
| Arun | 90000 |
| Priya | 75000 |
| Rahul | 80000 |
| Meena | 70000 |

### Logical operators: AND, OR, NOT
```sql
SELECT name FROM employees WHERE dept_id = 1 AND salary >= 75000;   -- Arun, Priya
SELECT name FROM employees WHERE dept_id = 3 OR salary > 85000;     -- Arun, Meena, Suresh
SELECT name FROM employees WHERE NOT dept_id = 1;                   -- not Engineering (NULL row excluded!)
```
**Precedence:** `NOT` > `AND` > `OR`. Use brackets:
```sql
-- female employees of dept 1 or 2
SELECT name FROM employees WHERE gender = 'F' AND (dept_id = 1 OR dept_id = 2);
-- Priya, Divya, Sneha
```

### IN / NOT IN
```sql
SELECT name FROM employees WHERE dept_id IN (1, 3);
-- Arun, Priya, Karthik, Divya, Meena, Suresh
```
⚠️ `NOT IN` with a list containing NULL returns **nothing** (see file 13).

### BETWEEN (inclusive on both ends)
```sql
SELECT name, salary FROM employees WHERE salary BETWEEN 50000 AND 70000;
-- Karthik 60000, Divya 60000, Sneha 55000, Meena 70000, Anitha 50000
SELECT name FROM employees WHERE hire_date BETWEEN '2021-01-01' AND '2021-12-31';
-- Karthik, Sneha
```

### LIKE – pattern match
| Wildcard | Meaning |
|---|---|
| `%` | any number of characters (0 or more) |
| `_` | exactly one character |

```sql
SELECT name FROM employees WHERE name LIKE 'S%';     -- starts with S: Sneha, Suresh
SELECT name FROM employees WHERE name LIKE '%a';     -- ends with a: Priya, Divya, Sneha, Meena, Anitha
SELECT name FROM employees WHERE name LIKE '%ar%';   -- contains "ar": Arun, Karthik
SELECT name FROM employees WHERE name LIKE '_a%';    -- 2nd letter a: Karthik, Rahul
SELECT name FROM employees WHERE name LIKE '_____';  -- exactly 5 letters: Priya, Divya, Rahul, Sneha, Vijay, Meena
SELECT email FROM employees WHERE email LIKE '%\_%'; -- contains a real underscore (escape with \)
```
In MySQL, LIKE is **case-insensitive** with the default collation. For regex use `REGEXP`:
```sql
SELECT name FROM employees WHERE name REGEXP '^[AEIOU]';   -- starts with a vowel: Arun, Anitha
```

### IS NULL / IS NOT NULL
```sql
SELECT name FROM employees WHERE dept_id IS NULL;      -- Anitha
SELECT name FROM employees WHERE manager_id IS NULL;   -- Arun, Rahul, Meena, Anitha (top managers + Anitha)
```
⚠️ `WHERE dept_id = NULL` **never** works (NULL is unknown). Always use `IS NULL`.

### Dates in WHERE
```sql
SELECT name FROM employees WHERE YEAR(hire_date) = 2023;          -- Vijay, Suresh
SELECT name FROM employees WHERE hire_date >= '2023-01-01';       -- Vijay, Suresh, Anitha (index-friendly)
```

## Practice
1. Employees in dept 2 earning less than 60000 → `SELECT name FROM employees WHERE dept_id = 2 AND salary < 60000;` (Sneha, Vijay)
2. Names containing 'i' → `SELECT name FROM employees WHERE name LIKE '%i%';` (Priya, Karthik, Divya, Vijay, Anitha)
3. Employees who have a manager → `SELECT name FROM employees WHERE manager_id IS NOT NULL;` (Priya, Karthik, Divya, Sneha, Vijay, Suresh)
4. Projects with budget between 1 and 3 lakh → `SELECT project_name FROM projects WHERE budget BETWEEN 100000 AND 300000;` (Mobile App, Sales Portal, Hiring Tool, Chatbot)
5. Departments in Chennai or Mumbai → `SELECT dept_name FROM departments WHERE location IN ('Chennai', 'Mumbai');`
