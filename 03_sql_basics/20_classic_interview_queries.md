# 20 – Classic SQL Interview Queries

These come up again and again. Learn **2–3 ways** for each.

## 1. Second highest salary
```sql
-- Way 1: subquery
SELECT MAX(salary) FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);

-- Way 2: LIMIT/OFFSET on distinct values
SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 1;

-- Way 3: DENSE_RANK
SELECT salary FROM (
    SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS r FROM employees
) t WHERE r = 2 LIMIT 1;
```
Answer: **80000**. Return NULL (not empty) when there is no 2nd: Way 1 does that automatically.

## 2. Nth highest salary (general)
```sql
-- N = 4
SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 3;   -- 70000

-- correlated version (works everywhere): count how many distinct salaries are greater
SELECT DISTINCT salary FROM employees e1
WHERE 3 = (SELECT COUNT(DISTINCT salary) FROM employees e2 WHERE e2.salary > e1.salary);   -- N-1 = 3
```
As a function:
```sql
DELIMITER $$
CREATE FUNCTION nth_salary(n INT) RETURNS DECIMAL(10,2) DETERMINISTIC
BEGIN
    DECLARE m INT DEFAULT n - 1;
    RETURN (SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET m);
END $$
DELIMITER ;
```

## 3. Highest salary in each department (with name)
```sql
SELECT e.name, e.dept_id, e.salary
FROM employees e
JOIN (SELECT dept_id, MAX(salary) AS mx FROM employees GROUP BY dept_id) m
  ON e.dept_id = m.dept_id AND e.salary = m.mx;
```
Arun, Rahul, Meena.

## 4. Top N per group – top 2 salaries per department
```sql
WITH ranked AS (
    SELECT name, dept_id, salary,
           DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS r
    FROM employees
)
SELECT * FROM ranked WHERE r <= 2;
```

## 5. Find duplicate rows
```sql
-- duplicate salaries
SELECT salary, COUNT(*) FROM employees GROUP BY salary HAVING COUNT(*) > 1;

-- duplicate on multiple columns
SELECT name, email, COUNT(*) FROM customers GROUP BY name, email HAVING COUNT(*) > 1;
```

## 6. Delete duplicates, keep one (lowest id)
```sql
-- Way 1: self join
DELETE c1 FROM customers c1
JOIN customers c2
  ON c1.email = c2.email AND c1.id > c2.id;

-- Way 2: ROW_NUMBER
DELETE FROM customers WHERE id IN (
    SELECT id FROM (
        SELECT id, ROW_NUMBER() OVER (PARTITION BY email ORDER BY id) AS rn
        FROM customers
    ) t WHERE rn > 1
);
```
(The extra wrapper `SELECT id FROM (...) t` is needed in MySQL because you cannot select from the table you delete from directly.)

## 7. Employees earning more than their manager
```sql
SELECT e.name FROM employees e
JOIN employees m ON e.manager_id = m.emp_id
WHERE e.salary > m.salary;
```

## 8. Departments with no employees / rows with no match
```sql
SELECT d.dept_name FROM departments d
LEFT JOIN employees e ON e.dept_id = d.dept_id
WHERE e.emp_id IS NULL;
```

## 9. Count employees per department including zero
```sql
SELECT d.dept_name, COUNT(e.emp_id) FROM departments d
LEFT JOIN employees e ON e.dept_id = d.dept_id GROUP BY d.dept_name;
```

## 10. Odd / even rows
```sql
SELECT * FROM employees WHERE MOD(emp_id, 2) = 1;            -- by id
SELECT * FROM (SELECT e.*, ROW_NUMBER() OVER (ORDER BY emp_id) rn FROM employees e) t
WHERE rn % 2 = 0;                                            -- by position
```

## 11. First and last record
```sql
SELECT * FROM employees ORDER BY emp_id LIMIT 1;
SELECT * FROM employees ORDER BY emp_id DESC LIMIT 1;
```

## 12. Last 3 records in original order
```sql
SELECT * FROM (SELECT * FROM employees ORDER BY emp_id DESC LIMIT 3) t ORDER BY emp_id;
```

## 13. Swap values (M ↔ F) in one UPDATE
```sql
UPDATE employees SET gender = CASE gender WHEN 'M' THEN 'F' WHEN 'F' THEN 'M' END;
```

## 14. Copy table structure only / with data
```sql
CREATE TABLE emp2 LIKE employees;                       -- structure + indexes
CREATE TABLE emp3 AS SELECT * FROM employees;           -- structure + data
CREATE TABLE emp4 AS SELECT * FROM employees WHERE 1 = 0;   -- structure only
```

## 15. Cumulative / running sum
```sql
SELECT name, salary, SUM(salary) OVER (ORDER BY emp_id) AS running FROM employees;
-- without window functions:
SELECT e1.emp_id, e1.salary,
       (SELECT SUM(e2.salary) FROM employees e2 WHERE e2.emp_id <= e1.emp_id) AS running
FROM employees e1;
```

## 16. Consecutive values – e.g. a number appearing 3 times in a row
Table `logs(id, num)`:
```sql
SELECT DISTINCT l1.num
FROM logs l1
JOIN logs l2 ON l2.id = l1.id + 1 AND l2.num = l1.num
JOIN logs l3 ON l3.id = l1.id + 2 AND l3.num = l1.num;

-- with window functions
SELECT DISTINCT num FROM (
    SELECT num, LAG(num, 1) OVER (ORDER BY id) p1, LAG(num, 2) OVER (ORDER BY id) p2 FROM logs
) t WHERE num = p1 AND num = p2;
```

## 17. Day-over-day change (e.g. temperature higher than yesterday)
Table `weather(id, record_date, temp)`:
```sql
SELECT w1.id FROM weather w1
JOIN weather w2 ON w1.record_date = DATE_ADD(w2.record_date, INTERVAL 1 DAY)
WHERE w1.temp > w2.temp;
```

## 18. Customers who never ordered
```sql
SELECT c.name FROM customers c
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id);
```

## 19. Customers who bought ALL products (relational division)
```sql
SELECT customer_id FROM orders
GROUP BY customer_id
HAVING COUNT(DISTINCT product_id) = (SELECT COUNT(*) FROM products);
```

## 20. Month-wise total and month-over-month growth
Table `orders(order_id, order_date, amount)`:
```sql
WITH monthly AS (
    SELECT DATE_FORMAT(order_date, '%Y-%m') AS mon, SUM(amount) AS total
    FROM orders GROUP BY mon
)
SELECT mon, total,
       total - LAG(total) OVER (ORDER BY mon) AS change_amt,
       ROUND(100 * (total - LAG(total) OVER (ORDER BY mon)) / LAG(total) OVER (ORDER BY mon), 2) AS growth_pct
FROM monthly;
```

## 21. Median salary
```sql
SELECT AVG(salary) AS median FROM (
    SELECT salary,
           ROW_NUMBER() OVER (ORDER BY salary) AS rn,
           COUNT(*) OVER () AS cnt
    FROM employees
) t
WHERE rn IN (FLOOR((cnt + 1) / 2), CEIL((cnt + 1) / 2));
-- 10 rows → avg of 5th and 6th = (60000 + 60000)/2 = 60000
```

## 22. Find gaps in an id sequence
```sql
SELECT a.emp_id + 1 AS missing_from
FROM employees a
LEFT JOIN employees b ON b.emp_id = a.emp_id + 1
WHERE b.emp_id IS NULL AND a.emp_id < (SELECT MAX(emp_id) FROM employees);
```

## 23. Employees who joined in the same month as their manager
```sql
SELECT e.name FROM employees e JOIN employees m ON e.manager_id = m.emp_id
WHERE MONTH(e.hire_date) = MONTH(m.hire_date);
```

## 24. Show employees and total count on every row
```sql
SELECT name, COUNT(*) OVER () AS total_employees FROM employees;
```

## 25. Get the department with max employees (handle ties)
```sql
SELECT dept_id, COUNT(*) AS c FROM employees GROUP BY dept_id
HAVING COUNT(*) = (SELECT MAX(c2) FROM (SELECT COUNT(*) c2 FROM employees GROUP BY dept_id) t);
```

## Common mistakes interviewers look for
| Mistake | Fix |
|---|---|
| `= NULL` | `IS NULL` |
| `NOT IN` with NULLs in subquery | `NOT EXISTS` |
| `COUNT(*)` in LEFT JOIN gives 1 for empty groups | `COUNT(child.id)` |
| Non-aggregated column in SELECT with GROUP BY | add it to GROUP BY or aggregate it |
| Filtering right table of a LEFT JOIN in WHERE | move condition into ON |
| Alias used in WHERE | repeat expression or use subquery |
| `LIMIT` without `ORDER BY` | always add ORDER BY – otherwise order is random |
| Second highest using `LIMIT 1,1` without DISTINCT | ties break it – use DISTINCT or DENSE_RANK |
