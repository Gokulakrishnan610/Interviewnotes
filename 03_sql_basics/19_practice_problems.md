# 19 – Practice Problems (with answers)

All problems use [`sample_db.sql`](sample_db.sql). **Try first, then open the answer.**
Expected results are given so you can check yourself.

Levels: 🟢 Easy (1–15) · 🟡 Medium (16–35) · 🔴 Hard (36–50)

---

## 🟢 Easy

**1. Show all departments.**
<details><summary>Input tables</summary>

<div class="io">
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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT * FROM departments;
```

**Output** – 4 rows

| dept_id | dept_name | location |
|---|---|---|
| 1 | Engineering | Chennai |
| 2 | Sales | Mumbai |
| 3 | HR | Chennai |
| 4 | Support | Bangalore |

</details>

**2. Show name and salary of all employees.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, salary FROM employees;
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

</details>

**3. Employees with salary more than 70000.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, salary FROM employees WHERE salary > 70000;
```

**Output** – 3 rows

| name | salary |
|---|---|
| Arun | 90000 |
| Priya | 75000 |
| Rahul | 80000 |

</details>

**4. Female employees.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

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
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name FROM employees WHERE gender = 'F';
```

**Output** – 5 rows

| name |
|---|
| Priya |
| Divya |
| Sneha |
| Meena |
| Anitha |

</details>

**5. Employees whose name starts with 'A'.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name |
|---|---|
| 1 | Arun |
| 2 | Priya |
| 3 | Karthik |
| 4 | Divya |
| 5 | Rahul |
| 6 | Sneha |
| 7 | Vijay |
| 8 | Meena |
| 9 | Suresh |
| 10 | Anitha |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name FROM employees WHERE name LIKE 'A%';
```

**Output** – 2 rows

| name |
|---|
| Arun |
| Anitha |

</details>

**6. Employees hired after 2021-12-31.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, hire_date FROM employees WHERE hire_date > '2021-12-31';
```

**Output** – 4 rows

| name | hire_date |
|---|---|
| Divya | 2022-05-20 |
| Vijay | 2023-02-01 |
| Suresh | 2023-08-08 |
| Anitha | 2024-01-10 |

</details>

**7. Employees ordered by salary, highest first.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, salary FROM employees ORDER BY salary DESC;
```

**Output** – 10 rows

| name | salary |
|---|---|
| Arun | 90000 |
| Rahul | 80000 |
| Priya | 75000 |
| Meena | 70000 |
| Karthik | 60000 |
| Divya | 60000 |
| Sneha | 55000 |
| Anitha | 50000 |
| Vijay | 45000 |
| Suresh | 40000 |

</details>

**8. Top 3 highest paid employees.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 3;
```

**Output** – 3 rows

| name | salary |
|---|---|
| Arun | 90000 |
| Rahul | 80000 |
| Priya | 75000 |

</details>

**9. How many employees are there?**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name |
|---|---|
| 1 | Arun |
| 2 | Priya |
| 3 | Karthik |
| 4 | Divya |
| 5 | Rahul |
| 6 | Sneha |
| 7 | Vijay |
| 8 | Meena |
| 9 | Suresh |
| 10 | Anitha |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT COUNT(*) FROM employees;
```

**Output**

| COUNT(\*) |
|---|
| 10 |

</details>

**10. Total, average, min, max salary.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT SUM(salary), AVG(salary), MIN(salary), MAX(salary) FROM employees;
```

**Output**

| SUM(salary) | AVG(salary) | MIN(salary) | MAX(salary) |
|---|---|---|---|
| 625000 | 62500 | 40000 | 90000 |

</details>

**11. Employees with no department.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 1 |
| 5 | Rahul | 2 |
| 6 | Sneha | 2 |
| 7 | Vijay | 2 |
| 8 | Meena | 3 |
| 9 | Suresh | 3 |
| 10 | Anitha | NULL |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name FROM employees WHERE dept_id IS NULL;
```

**Output**

| name |
|---|
| Anitha |

</details>

**12. Distinct locations of departments.**
<details><summary>Input tables</summary>

<div class="io">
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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT DISTINCT location FROM departments;
```

**Output** – 3 rows

| location |
|---|
| Chennai |
| Mumbai |
| Bangalore |

</details>

**13. Employees with salary between 45000 and 60000 (inclusive).**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, salary FROM employees WHERE salary BETWEEN 45000 AND 60000;
```

**Output** – 5 rows

| name | salary |
|---|---|
| Karthik | 60000 |
| Divya | 60000 |
| Sneha | 55000 |
| Vijay | 45000 |
| Anitha | 50000 |

</details>

**14. Employees in departments 2 or 3.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 1 |
| 5 | Rahul | 2 |
| 6 | Sneha | 2 |
| 7 | Vijay | 2 |
| 8 | Meena | 3 |
| 9 | Suresh | 3 |
| 10 | Anitha | NULL |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name FROM employees WHERE dept_id IN (2, 3);
```

**Output** – 5 rows

| name |
|---|
| Rahul |
| Sneha |
| Vijay |
| Meena |
| Suresh |

</details>

**15. Show name and annual salary (salary × 12) as `annual`.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, salary * 12 AS annual FROM employees;
```

**Output** – 10 rows

| name | annual |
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

</details>

---

## 🟡 Medium

**16. Number of employees in each department (dept_id).**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 1 |
| 5 | Rahul | 2 |
| 6 | Sneha | 2 |
| 7 | Vijay | 2 |
| 8 | Meena | 3 |
| 9 | Suresh | 3 |
| 10 | Anitha | NULL |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT dept_id, COUNT(*) FROM employees GROUP BY dept_id;
```

**Output** – 4 rows

| dept_id | COUNT(\*) |
|---|---|
| NULL | 1 |
| 1 | 4 |
| 2 | 3 |
| 3 | 2 |

</details>

**17. Number of employees in each department by name, including departments with 0.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
<div>

**Input: `employees`**

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 1 |
| 5 | Rahul | 2 |
| 6 | Sneha | 2 |
| 7 | Vijay | 2 |
| 8 | Meena | 3 |
| 9 | Suresh | 3 |
| 10 | Anitha | NULL |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT d.dept_name, COUNT(e.emp_id) AS cnt
FROM departments d
LEFT JOIN employees e ON d.dept_id = e.dept_id
GROUP BY d.dept_name;
```

**Output** – 4 rows

| dept_name | cnt |
|---|---|
| Engineering | 4 |
| HR | 2 |
| Sales | 3 |
| Support | 0 |

</details>

**18. Average salary per department, only where average > 58000.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT dept_id, AVG(salary) AS avg_sal
FROM employees
GROUP BY dept_id
HAVING AVG(salary) > 58000;
```

**Output** – 2 rows

| dept_id | avg_sal |
|---|---|
| 1 | 71250 |
| 2 | 60000 |

</details>

**19. Employee name with department name.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 1 |
| 5 | Rahul | 2 |
| 6 | Sneha | 2 |
| 7 | Vijay | 2 |
| 8 | Meena | 3 |
| 9 | Suresh | 3 |
| 10 | Anitha | NULL |

</div>
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT e.name, d.dept_name
FROM employees e JOIN departments d ON e.dept_id = d.dept_id;
```

**Output** – 9 rows

| name | dept_name |
|---|---|
| Arun | Engineering |
| Priya | Engineering |
| Karthik | Engineering |
| Divya | Engineering |
| Meena | HR |
| Suresh | HR |
| Rahul | Sales |
| Sneha | Sales |
| Vijay | Sales |

9 rows (Anitha not included)
</details>

**20. All employees with department name, show 'No Department' when missing.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 1 |
| 5 | Rahul | 2 |
| 6 | Sneha | 2 |
| 7 | Vijay | 2 |
| 8 | Meena | 3 |
| 9 | Suresh | 3 |
| 10 | Anitha | NULL |

</div>
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT e.name, COALESCE(d.dept_name, 'No Department') AS dept
FROM employees e LEFT JOIN departments d ON e.dept_id = d.dept_id;
```

**Output** – 10 rows

| name | dept |
|---|---|
| Arun | Engineering |
| Priya | Engineering |
| Karthik | Engineering |
| Divya | Engineering |
| Rahul | Sales |
| Sneha | Sales |
| Vijay | Sales |
| Meena | HR |
| Suresh | HR |
| Anitha | No Department |

</details>

**21. Departments that have no employees.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
<div>

**Input: `employees`**

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 1 |
| 5 | Rahul | 2 |
| 6 | Sneha | 2 |
| 7 | Vijay | 2 |
| 8 | Meena | 3 |
| 9 | Suresh | 3 |
| 10 | Anitha | NULL |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT d.dept_name
FROM departments d LEFT JOIN employees e ON d.dept_id = e.dept_id
WHERE e.emp_id IS NULL;
```

**Output**

| dept_name |
|---|
| Support |

</details>

**22. Each employee and their manager's name (include employees without manager).**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | manager_id |
|---|---|---|
| 1 | Arun | NULL |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 2 |
| 5 | Rahul | NULL |
| 6 | Sneha | 5 |
| 7 | Vijay | 5 |
| 8 | Meena | NULL |
| 9 | Suresh | 8 |
| 10 | Anitha | NULL |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT e.name AS employee, m.name AS manager
FROM employees e LEFT JOIN employees m ON e.manager_id = m.emp_id;
```

**Output** – 10 rows

| employee | manager |
|---|---|
| Arun | NULL |
| Priya | Arun |
| Karthik | Arun |
| Divya | Priya |
| Rahul | NULL |
| Sneha | Rahul |
| Vijay | Rahul |
| Meena | NULL |
| Suresh | Meena |
| Anitha | NULL |

</details>

**23. Employees earning more than the company average.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, salary FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
```

**Output** – 4 rows

| name | salary |
|---|---|
| Arun | 90000 |
| Priya | 75000 |
| Rahul | 80000 |
| Meena | 70000 |

</details>

**24. Second highest salary.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT MAX(salary) FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```

**Output**

| MAX(salary) |
|---|
| 80000 |

80000 (more ways in file 20)
</details>

**25. Employees working in Chennai.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 1 |
| 5 | Rahul | 2 |
| 6 | Sneha | 2 |
| 7 | Vijay | 2 |
| 8 | Meena | 3 |
| 9 | Suresh | 3 |
| 10 | Anitha | NULL |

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT e.name FROM employees e
JOIN departments d ON e.dept_id = d.dept_id
WHERE d.location = 'Chennai';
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

</details>

**26. Number of projects per department name.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
<div>

**Input: `projects`**

| project_id | project_name | dept_id |
|---|---|---|
| 101 | CRM Revamp | 1 |
| 102 | Mobile App | 1 |
| 103 | Sales Portal | 2 |
| 104 | Hiring Tool | 3 |
| 105 | Chatbot | 4 |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT d.dept_name, COUNT(p.project_id) AS projects
FROM departments d LEFT JOIN projects p ON d.dept_id = p.dept_id
GROUP BY d.dept_name;
```

**Output** – 4 rows

| dept_name | projects |
|---|---|
| Engineering | 2 |
| HR | 1 |
| Sales | 1 |
| Support | 1 |

</details>

**27. Employees not assigned to any project.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name |
|---|---|
| 1 | Arun |
| 2 | Priya |
| 3 | Karthik |
| 4 | Divya |
| 5 | Rahul |
| 6 | Sneha |
| 7 | Vijay |
| 8 | Meena |
| 9 | Suresh |
| 10 | Anitha |

</div>
<div>

**Input: `emp_projects`**

| emp_id | project_id |
|---|---|
| 1 | 101 |
| 2 | 101 |
| 2 | 102 |
| 3 | 102 |
| 4 | 102 |
| 5 | 103 |
| 6 | 103 |
| 8 | 104 |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT e.name FROM employees e
WHERE NOT EXISTS (SELECT 1 FROM emp_projects ep WHERE ep.emp_id = e.emp_id);
```

**Output** – 3 rows

| name |
|---|
| Vijay |
| Suresh |
| Anitha |

</details>

**28. Projects with no employees.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `projects`**

| project_id | project_name |
|---|---|
| 101 | CRM Revamp |
| 102 | Mobile App |
| 103 | Sales Portal |
| 104 | Hiring Tool |
| 105 | Chatbot |

</div>
<div>

**Input: `emp_projects`**

| emp_id | project_id |
|---|---|
| 1 | 101 |
| 2 | 101 |
| 2 | 102 |
| 3 | 102 |
| 4 | 102 |
| 5 | 103 |
| 6 | 103 |
| 8 | 104 |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT p.project_name FROM projects p
LEFT JOIN emp_projects ep ON p.project_id = ep.project_id
WHERE ep.emp_id IS NULL;
```

**Output**

| project_name |
|---|
| Chatbot |

</details>

**29. Employee names working on 'Mobile App'.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name |
|---|---|
| 1 | Arun |
| 2 | Priya |
| 3 | Karthik |
| 4 | Divya |
| 5 | Rahul |
| 6 | Sneha |
| 7 | Vijay |
| 8 | Meena |
| 9 | Suresh |
| 10 | Anitha |

</div>
<div>

**Input: `emp_projects`**

| emp_id | project_id |
|---|---|
| 1 | 101 |
| 2 | 101 |
| 2 | 102 |
| 3 | 102 |
| 4 | 102 |
| 5 | 103 |
| 6 | 103 |
| 8 | 104 |

</div>
<div>

**Input: `projects`**

| project_id | project_name |
|---|---|
| 101 | CRM Revamp |
| 102 | Mobile App |
| 103 | Sales Portal |
| 104 | Hiring Tool |
| 105 | Chatbot |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT e.name FROM employees e
JOIN emp_projects ep ON e.emp_id = ep.emp_id
JOIN projects p ON ep.project_id = p.project_id
WHERE p.project_name = 'Mobile App';
```

**Output** – 3 rows

| name |
|---|
| Priya |
| Karthik |
| Divya |

</details>

**30. Employees working on more than one project.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name |
|---|---|
| 1 | Arun |
| 2 | Priya |
| 3 | Karthik |
| 4 | Divya |
| 5 | Rahul |
| 6 | Sneha |
| 7 | Vijay |
| 8 | Meena |
| 9 | Suresh |
| 10 | Anitha |

</div>
<div>

**Input: `emp_projects`**

| emp_id | project_id |
|---|---|
| 1 | 101 |
| 2 | 101 |
| 2 | 102 |
| 3 | 102 |
| 4 | 102 |
| 5 | 103 |
| 6 | 103 |
| 8 | 104 |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT e.name, COUNT(*) AS projects
FROM employees e JOIN emp_projects ep ON e.emp_id = ep.emp_id
GROUP BY e.emp_id, e.name
HAVING COUNT(*) > 1;
```

**Output**

| name | projects |
|---|---|
| Priya | 2 |

</details>

**31. Number of employees hired each year.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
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

</details>

**32. Salary band label (High ≥ 80000, Medium ≥ 55000, else Low) for each employee.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, salary,
       CASE WHEN salary >= 80000 THEN 'High'
            WHEN salary >= 55000 THEN 'Medium'
            ELSE 'Low' END AS band
FROM employees;
```

**Output** – 10 rows

| name | salary | band |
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

</details>

**33. Duplicate salaries (salary values that appear more than once).**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT salary, COUNT(*) FROM employees GROUP BY salary HAVING COUNT(*) > 1;
```

**Output**

| salary | COUNT(\*) |
|---|---|
| 60000 | 2 |

</details>

**34. Department with the highest total salary.**
<details><summary>Input tables</summary>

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
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT d.dept_name, SUM(e.salary) AS total
FROM employees e JOIN departments d ON e.dept_id = d.dept_id
GROUP BY d.dept_name
ORDER BY total DESC
LIMIT 1;
```

**Output**

| dept_name | total |
|---|---|
| Engineering | 285000 |

</details>

**35. Managers and how many direct reports they have.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | manager_id |
|---|---|---|
| 1 | Arun | NULL |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 2 |
| 5 | Rahul | NULL |
| 6 | Sneha | 5 |
| 7 | Vijay | 5 |
| 8 | Meena | NULL |
| 9 | Suresh | 8 |
| 10 | Anitha | NULL |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT m.name, COUNT(*) AS reports
FROM employees e JOIN employees m ON e.manager_id = m.emp_id
GROUP BY m.emp_id, m.name;
```

**Output** – 4 rows

| name | reports |
|---|---|
| Arun | 2 |
| Priya | 1 |
| Rahul | 2 |
| Meena | 1 |

</details>

---

## 🔴 Hard

**36. Employees earning more than their department's average.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT e.name, e.dept_id, e.salary
FROM employees e
WHERE e.salary > (SELECT AVG(salary) FROM employees x WHERE x.dept_id = e.dept_id);
```

**Output** – 4 rows

| name | dept_id | salary |
|---|---|---|
| Arun | 1 | 90000 |
| Priya | 1 | 75000 |
| Rahul | 2 | 80000 |
| Meena | 3 | 70000 |

</details>

**37. Highest paid employee in each department (with name).**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, dept_id, salary FROM (
    SELECT name, dept_id, salary,
           RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rnk
    FROM employees WHERE dept_id IS NOT NULL
) t WHERE rnk = 1;
```

**Output** – 3 rows

| name | dept_id | salary |
|---|---|---|
| Arun | 1 | 90000 |
| Rahul | 2 | 80000 |
| Meena | 3 | 70000 |

</details>

**38. 3rd highest distinct salary.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 2;
```

**Output**

| salary |
|---|
| 75000 |

</details>

**39. Rank all employees by salary with DENSE_RANK.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk FROM employees;
```

**Output** – 10 rows

| name | salary | rnk |
|---|---|---|
| Arun | 90000 | 1 |
| Rahul | 80000 | 2 |
| Priya | 75000 | 3 |
| Meena | 70000 | 4 |
| Karthik | 60000 | 5 |
| Divya | 60000 | 5 |
| Sneha | 55000 | 6 |
| Anitha | 50000 | 7 |
| Vijay | 45000 | 8 |
| Suresh | 40000 | 9 |

Karthik and Divya both 5, Sneha 6
</details>

**40. Running total of salary in order of hire date.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, hire_date, SUM(salary) OVER (ORDER BY hire_date) AS running_total
FROM employees;
```

**Output** – 10 rows

| name | hire_date | running_total |
|---|---|---|
| Meena | 2017-06-18 | 70000 |
| Rahul | 2018-11-05 | 150000 |
| Arun | 2019-03-10 | 240000 |
| Priya | 2020-07-01 | 315000 |
| Karthik | 2021-01-15 | 375000 |
| Sneha | 2021-09-12 | 430000 |
| Divya | 2022-05-20 | 490000 |
| Vijay | 2023-02-01 | 535000 |
| Suresh | 2023-08-08 | 575000 |
| Anitha | 2024-01-10 | 625000 |

Ends at 625000
</details>

**41. Each employee's salary and the difference from the highest salary in their department.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, dept_id, salary,
       MAX(salary) OVER (PARTITION BY dept_id) - salary AS gap_to_top
FROM employees;
```

**Output** – 10 rows

| name | dept_id | salary | gap_to_top |
|---|---|---|---|
| Anitha | NULL | 50000 | 0 |
| Arun | 1 | 90000 | 0 |
| Priya | 1 | 75000 | 15000 |
| Karthik | 1 | 60000 | 30000 |
| Divya | 1 | 60000 | 30000 |
| Rahul | 2 | 80000 | 0 |
| Sneha | 2 | 55000 | 25000 |
| Vijay | 2 | 45000 | 35000 |
| Meena | 3 | 70000 | 0 |
| Suresh | 3 | 40000 | 30000 |

</details>

**42. Departments where every employee earns more than 50000.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT dept_id FROM employees
WHERE dept_id IS NOT NULL
GROUP BY dept_id
HAVING MIN(salary) > 50000;
```

**Output**

| dept_id |
|---|
| 1 |

1 (Engineering)
</details>

**43. Employees who earn the same salary as someone else.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, salary FROM employees
WHERE salary IN (SELECT salary FROM employees GROUP BY salary HAVING COUNT(*) > 1);
```

**Output** – 2 rows

| name | salary |
|---|---|
| Karthik | 60000 |
| Divya | 60000 |

</details>

**44. Full hierarchy under Rahul (emp 5) using a recursive CTE.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | manager_id |
|---|---|---|
| 1 | Arun | NULL |
| 2 | Priya | 1 |
| 3 | Karthik | 1 |
| 4 | Divya | 2 |
| 5 | Rahul | NULL |
| 6 | Sneha | 5 |
| 7 | Vijay | 5 |
| 8 | Meena | NULL |
| 9 | Suresh | 8 |
| 10 | Anitha | NULL |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
WITH RECURSIVE team AS (
    SELECT emp_id, name, 0 AS lvl FROM employees WHERE emp_id = 5
    UNION ALL
    SELECT e.emp_id, e.name, t.lvl + 1
    FROM employees e JOIN team t ON e.manager_id = t.emp_id
)
SELECT * FROM team;
```

**Output** – 3 rows

| emp_id | name | lvl |
|---|---|---|
| 5 | Rahul | 0 |
| 6 | Sneha | 1 |
| 7 | Vijay | 1 |

</details>

**45. Percentage of total company salary paid to each department.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT dept_id,
       SUM(salary) AS total,
       ROUND(100 * SUM(salary) / (SELECT SUM(salary) FROM employees), 2) AS pct
FROM employees
GROUP BY dept_id;
```

**Output** – 4 rows

| dept_id | total | pct |
|---|---|---|
| NULL | 50000 | 8 |
| 1 | 285000 | 45.6 |
| 2 | 180000 | 28.8 |
| 3 | 110000 | 17.6 |

</details>

**46. For each project: name, team size, and lead's name.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `projects`**

| project_id | project_name |
|---|---|
| 101 | CRM Revamp |
| 102 | Mobile App |
| 103 | Sales Portal |
| 104 | Hiring Tool |
| 105 | Chatbot |

</div>
<div>

**Input: `emp_projects`**

| emp_id | project_id | role |
|---|---|---|
| 1 | 101 | Lead |
| 2 | 101 | Developer |
| 2 | 102 | Developer |
| 3 | 102 | Developer |
| 4 | 102 | Tester |
| 5 | 103 | Lead |
| 6 | 103 | Analyst |
| 8 | 104 | Lead |

</div>
<div>

**Input: `employees`**

| emp_id | name |
|---|---|
| 1 | Arun |
| 2 | Priya |
| 3 | Karthik |
| 4 | Divya |
| 5 | Rahul |
| 6 | Sneha |
| 7 | Vijay |
| 8 | Meena |
| 9 | Suresh |
| 10 | Anitha |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT p.project_name,
       COUNT(ep.emp_id) AS team_size,
       MAX(CASE WHEN ep.role = 'Lead' THEN e.name END) AS lead_name
FROM projects p
LEFT JOIN emp_projects ep ON p.project_id = ep.project_id
LEFT JOIN employees e ON ep.emp_id = e.emp_id
GROUP BY p.project_id, p.project_name;
```

**Output** – 5 rows

| project_name | team_size | lead_name |
|---|---|---|
| CRM Revamp | 2 | Arun |
| Mobile App | 3 | NULL |
| Sales Portal | 2 | Rahul |
| Hiring Tool | 1 | Meena |
| Chatbot | 0 | NULL |

</details>

**47. Pivot: male and female count per department name in columns.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
<div>

**Input: `employees`**

| emp_id | name | gender | dept_id |
|---|---|---|---|
| 1 | Arun | M | 1 |
| 2 | Priya | F | 1 |
| 3 | Karthik | M | 1 |
| 4 | Divya | F | 1 |
| 5 | Rahul | M | 2 |
| 6 | Sneha | F | 2 |
| 7 | Vijay | M | 2 |
| 8 | Meena | F | 3 |
| 9 | Suresh | M | 3 |
| 10 | Anitha | F | NULL |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT d.dept_name,
       SUM(CASE WHEN e.gender = 'M' THEN 1 ELSE 0 END) AS male,
       SUM(CASE WHEN e.gender = 'F' THEN 1 ELSE 0 END) AS female
FROM departments d LEFT JOIN employees e ON d.dept_id = e.dept_id
GROUP BY d.dept_name;
```

**Output** – 4 rows

| dept_name | male | female |
|---|---|---|
| Engineering | 2 | 2 |
| HR | 1 | 1 |
| Sales | 2 | 1 |
| Support | 0 | 0 |

</details>

**48. Employee hired most recently in each department.**
<details><summary>Input tables</summary>

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | hire_date | dept_id |
|---|---|---|---|
| 1 | Arun | 2019-03-10 | 1 |
| 2 | Priya | 2020-07-01 | 1 |
| 3 | Karthik | 2021-01-15 | 1 |
| 4 | Divya | 2022-05-20 | 1 |
| 5 | Rahul | 2018-11-05 | 2 |
| 6 | Sneha | 2021-09-12 | 2 |
| 7 | Vijay | 2023-02-01 | 2 |
| 8 | Meena | 2017-06-18 | 3 |
| 9 | Suresh | 2023-08-08 | 3 |
| 10 | Anitha | 2024-01-10 | NULL |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, dept_id, hire_date FROM (
    SELECT name, dept_id, hire_date,
           ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY hire_date DESC) AS rn
    FROM employees WHERE dept_id IS NOT NULL
) t WHERE rn = 1;
```

**Output** – 3 rows

| name | dept_id | hire_date |
|---|---|---|
| Divya | 1 | 2022-05-20 |
| Vijay | 2 | 2023-02-01 |
| Suresh | 3 | 2023-08-08 |

</details>

**49. Gap in days between each hire and the previous hire.**
<details><summary>Input tables</summary>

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

</details>
<details><summary>Answer and output</summary>

```sql
SELECT name, hire_date,
       DATEDIFF(hire_date, LAG(hire_date) OVER (ORDER BY hire_date)) AS gap_days
FROM employees;
```

**Output** – 10 rows

| name | hire_date | gap_days |
|---|---|---|
| Meena | 2017-06-18 | NULL |
| Rahul | 2018-11-05 | 505 |
| Arun | 2019-03-10 | 125 |
| Priya | 2020-07-01 | 479 |
| Karthik | 2021-01-15 | 198 |
| Sneha | 2021-09-12 | 240 |
| Divya | 2022-05-20 | 250 |
| Vijay | 2023-02-01 | 257 |
| Suresh | 2023-08-08 | 188 |
| Anitha | 2024-01-10 | 155 |

First row (Meena) has NULL.
</details>

**50. Departments whose average salary is higher than the overall average of department averages.**
<details><summary>Input tables</summary>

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
<div>

**Input: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |
| 4 | Support |

</div>
</div>

</details>
<details><summary>Answer and output</summary>

```sql
WITH dept_avg AS (
    SELECT dept_id, AVG(salary) AS avg_sal
    FROM employees WHERE dept_id IS NOT NULL
    GROUP BY dept_id
)
SELECT d.dept_name, a.avg_sal
FROM dept_avg a JOIN departments d ON a.dept_id = d.dept_id
WHERE a.avg_sal > (SELECT AVG(avg_sal) FROM dept_avg);
```

**Output**

| dept_name | avg_sal |
|---|---|
| Engineering | 71250 |

Engineering 71250 (overall avg of averages = 62083.33)
</details>
