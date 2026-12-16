# 07 – ORDER BY, LIMIT / OFFSET, DISTINCT

## 1. ORDER BY

```sql
SELECT name, salary FROM employees ORDER BY salary;          -- ASC (default) low → high
SELECT name, salary FROM employees ORDER BY salary DESC;     -- high → low
SELECT name, dept_id, salary FROM employees
ORDER BY dept_id ASC, salary DESC;                           -- by dept, then highest salary first
SELECT name, salary * 12 AS yearly FROM employees ORDER BY yearly DESC;   -- by alias
SELECT name, salary FROM employees ORDER BY 2 DESC;          -- by column position (avoid)
```
- NULLs come **first** in ASC and **last** in DESC in MySQL.
- Custom order:
```sql
SELECT dept_name FROM departments ORDER BY FIELD(dept_name, 'HR', 'Sales', 'Engineering', 'Support');
```

## 2. LIMIT and OFFSET

```sql
SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 3;
```
| name | salary |
|---|---|
| Arun | 90000 |
| Rahul | 80000 |
| Priya | 75000 |

```sql
SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 1;   -- skip 1, take 1 → Rahul
SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 1, 1;         -- same: LIMIT offset, count
```

### Pagination
Page size = 5. Page `p` (starting at 1) → `LIMIT 5 OFFSET (p-1)*5`
```sql
SELECT * FROM employees ORDER BY emp_id LIMIT 5 OFFSET 0;   -- page 1
SELECT * FROM employees ORDER BY emp_id LIMIT 5 OFFSET 5;   -- page 2
```
Large OFFSET is slow (DB still reads and skips rows). Better: **keyset pagination**
```sql
SELECT * FROM employees WHERE emp_id > 5 ORDER BY emp_id LIMIT 5;   -- 5 = last id of previous page
```

Other databases: SQL Server `TOP 3` / `OFFSET 0 ROWS FETCH NEXT 3 ROWS ONLY`; Oracle `FETCH FIRST 3 ROWS ONLY` / `ROWNUM`.

## 3. DISTINCT – remove duplicate rows

```sql
SELECT DISTINCT dept_id FROM employees;           -- 1, 2, 3, NULL
SELECT DISTINCT location FROM departments;        -- Chennai, Mumbai, Bangalore
SELECT DISTINCT dept_id, gender FROM employees;   -- distinct COMBINATIONS
SELECT COUNT(DISTINCT dept_id) FROM employees;    -- 3 (NULL not counted)
```
DISTINCT applies to the **whole selected row**, not just the first column.

## Practice
1. Lowest paid 2 employees → `SELECT name, salary FROM employees ORDER BY salary LIMIT 2;` (Suresh 40000, Vijay 45000)
2. Most recently hired → `SELECT name FROM employees ORDER BY hire_date DESC LIMIT 1;` (Anitha)
3. Third highest salary row → `SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 2;` (Priya 75000)
4. All different roles in projects → `SELECT DISTINCT role FROM emp_projects;` (Lead, Developer, Tester, Analyst)
5. Employees sorted by name A→Z → `SELECT name FROM employees ORDER BY name;`
