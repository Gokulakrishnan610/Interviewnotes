# 19 – Practice Problems (with answers)

All problems use [`sample_db.sql`](sample_db.sql). **Try first, then open the answer.**
Expected results are given so you can check yourself.

Levels: 🟢 Easy (1–15) · 🟡 Medium (16–35) · 🔴 Hard (36–50)

---

## 🟢 Easy

**1. Show all departments.**
<details><summary>Answer</summary>

```sql
SELECT * FROM departments;
```
4 rows.
</details>

**2. Show name and salary of all employees.**
<details><summary>Answer</summary>

```sql
SELECT name, salary FROM employees;
```
</details>

**3. Employees with salary more than 70000.**
<details><summary>Answer</summary>

```sql
SELECT name, salary FROM employees WHERE salary > 70000;
```
Arun 90000, Priya 75000, Rahul 80000
</details>

**4. Female employees.**
<details><summary>Answer</summary>

```sql
SELECT name FROM employees WHERE gender = 'F';
```
Priya, Divya, Sneha, Meena, Anitha
</details>

**5. Employees whose name starts with 'A'.**
<details><summary>Answer</summary>

```sql
SELECT name FROM employees WHERE name LIKE 'A%';
```
Arun, Anitha
</details>

**6. Employees hired after 2021-12-31.**
<details><summary>Answer</summary>

```sql
SELECT name, hire_date FROM employees WHERE hire_date > '2021-12-31';
```
Divya, Vijay, Suresh, Anitha
</details>

**7. Employees ordered by salary, highest first.**
<details><summary>Answer</summary>

```sql
SELECT name, salary FROM employees ORDER BY salary DESC;
```
</details>

**8. Top 3 highest paid employees.**
<details><summary>Answer</summary>

```sql
SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 3;
```
Arun, Rahul, Priya
</details>

**9. How many employees are there?**
<details><summary>Answer</summary>

```sql
SELECT COUNT(*) FROM employees;
```
10
</details>

**10. Total, average, min, max salary.**
<details><summary>Answer</summary>

```sql
SELECT SUM(salary), AVG(salary), MIN(salary), MAX(salary) FROM employees;
```
625000, 62500, 40000, 90000
</details>

**11. Employees with no department.**
<details><summary>Answer</summary>

```sql
SELECT name FROM employees WHERE dept_id IS NULL;
```
Anitha
</details>

**12. Distinct locations of departments.**
<details><summary>Answer</summary>

```sql
SELECT DISTINCT location FROM departments;
```
Chennai, Mumbai, Bangalore
</details>

**13. Employees with salary between 45000 and 60000 (inclusive).**
<details><summary>Answer</summary>

```sql
SELECT name, salary FROM employees WHERE salary BETWEEN 45000 AND 60000;
```
Karthik, Divya, Sneha, Vijay, Anitha
</details>

**14. Employees in departments 2 or 3.**
<details><summary>Answer</summary>

```sql
SELECT name FROM employees WHERE dept_id IN (2, 3);
```
Rahul, Sneha, Vijay, Meena, Suresh
</details>

**15. Show name and annual salary (salary × 12) as `annual`.**
<details><summary>Answer</summary>

```sql
SELECT name, salary * 12 AS annual FROM employees;
```
</details>

---

## 🟡 Medium

**16. Number of employees in each department (dept_id).**
<details><summary>Answer</summary>

```sql
SELECT dept_id, COUNT(*) FROM employees GROUP BY dept_id;
```
NULL 1, 1 → 4, 2 → 3, 3 → 2
</details>

**17. Number of employees in each department by name, including departments with 0.**
<details><summary>Answer</summary>

```sql
SELECT d.dept_name, COUNT(e.emp_id) AS cnt
FROM departments d
LEFT JOIN employees e ON d.dept_id = e.dept_id
GROUP BY d.dept_name;
```
Engineering 4, Sales 3, HR 2, Support 0
</details>

**18. Average salary per department, only where average > 58000.**
<details><summary>Answer</summary>

```sql
SELECT dept_id, AVG(salary) AS avg_sal
FROM employees
GROUP BY dept_id
HAVING AVG(salary) > 58000;
```
1 → 71250, 2 → 60000
</details>

**19. Employee name with department name.**
<details><summary>Answer</summary>

```sql
SELECT e.name, d.dept_name
FROM employees e JOIN departments d ON e.dept_id = d.dept_id;
```
9 rows (Anitha not included)
</details>

**20. All employees with department name, show 'No Department' when missing.**
<details><summary>Answer</summary>

```sql
SELECT e.name, COALESCE(d.dept_name, 'No Department') AS dept
FROM employees e LEFT JOIN departments d ON e.dept_id = d.dept_id;
```
</details>

**21. Departments that have no employees.**
<details><summary>Answer</summary>

```sql
SELECT d.dept_name
FROM departments d LEFT JOIN employees e ON d.dept_id = e.dept_id
WHERE e.emp_id IS NULL;
```
Support
</details>

**22. Each employee and their manager's name (include employees without manager).**
<details><summary>Answer</summary>

```sql
SELECT e.name AS employee, m.name AS manager
FROM employees e LEFT JOIN employees m ON e.manager_id = m.emp_id;
```
</details>

**23. Employees earning more than the company average.**
<details><summary>Answer</summary>

```sql
SELECT name, salary FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
```
Arun, Priya, Rahul, Meena
</details>

**24. Second highest salary.**
<details><summary>Answer</summary>

```sql
SELECT MAX(salary) FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```
80000 (more ways in file 20)
</details>

**25. Employees working in Chennai.**
<details><summary>Answer</summary>

```sql
SELECT e.name FROM employees e
JOIN departments d ON e.dept_id = d.dept_id
WHERE d.location = 'Chennai';
```
Arun, Priya, Karthik, Divya, Meena, Suresh
</details>

**26. Number of projects per department name.**
<details><summary>Answer</summary>

```sql
SELECT d.dept_name, COUNT(p.project_id) AS projects
FROM departments d LEFT JOIN projects p ON d.dept_id = p.dept_id
GROUP BY d.dept_name;
```
Engineering 2, Sales 1, HR 1, Support 1
</details>

**27. Employees not assigned to any project.**
<details><summary>Answer</summary>

```sql
SELECT e.name FROM employees e
WHERE NOT EXISTS (SELECT 1 FROM emp_projects ep WHERE ep.emp_id = e.emp_id);
```
Vijay, Suresh, Anitha
</details>

**28. Projects with no employees.**
<details><summary>Answer</summary>

```sql
SELECT p.project_name FROM projects p
LEFT JOIN emp_projects ep ON p.project_id = ep.project_id
WHERE ep.emp_id IS NULL;
```
Chatbot
</details>

**29. Employee names working on 'Mobile App'.**
<details><summary>Answer</summary>

```sql
SELECT e.name FROM employees e
JOIN emp_projects ep ON e.emp_id = ep.emp_id
JOIN projects p ON ep.project_id = p.project_id
WHERE p.project_name = 'Mobile App';
```
Priya, Karthik, Divya
</details>

**30. Employees working on more than one project.**
<details><summary>Answer</summary>

```sql
SELECT e.name, COUNT(*) AS projects
FROM employees e JOIN emp_projects ep ON e.emp_id = ep.emp_id
GROUP BY e.emp_id, e.name
HAVING COUNT(*) > 1;
```
Priya 2
</details>

**31. Number of employees hired each year.**
<details><summary>Answer</summary>

```sql
SELECT YEAR(hire_date) AS yr, COUNT(*) FROM employees GROUP BY yr ORDER BY yr;
```
2017:1, 2018:1, 2019:1, 2020:1, 2021:2, 2022:1, 2023:2, 2024:1
</details>

**32. Salary band label (High ≥ 80000, Medium ≥ 55000, else Low) for each employee.**
<details><summary>Answer</summary>

```sql
SELECT name, salary,
       CASE WHEN salary >= 80000 THEN 'High'
            WHEN salary >= 55000 THEN 'Medium'
            ELSE 'Low' END AS band
FROM employees;
```
</details>

**33. Duplicate salaries (salary values that appear more than once).**
<details><summary>Answer</summary>

```sql
SELECT salary, COUNT(*) FROM employees GROUP BY salary HAVING COUNT(*) > 1;
```
60000 → 2
</details>

**34. Department with the highest total salary.**
<details><summary>Answer</summary>

```sql
SELECT d.dept_name, SUM(e.salary) AS total
FROM employees e JOIN departments d ON e.dept_id = d.dept_id
GROUP BY d.dept_name
ORDER BY total DESC
LIMIT 1;
```
Engineering 285000
</details>

**35. Managers and how many direct reports they have.**
<details><summary>Answer</summary>

```sql
SELECT m.name, COUNT(*) AS reports
FROM employees e JOIN employees m ON e.manager_id = m.emp_id
GROUP BY m.emp_id, m.name;
```
Arun 2, Priya 1, Rahul 2, Meena 1
</details>

---

## 🔴 Hard

**36. Employees earning more than their department's average.**
<details><summary>Answer</summary>

```sql
SELECT e.name, e.dept_id, e.salary
FROM employees e
WHERE e.salary > (SELECT AVG(salary) FROM employees x WHERE x.dept_id = e.dept_id);
```
Arun, Priya, Rahul, Meena
</details>

**37. Highest paid employee in each department (with name).**
<details><summary>Answer</summary>

```sql
SELECT name, dept_id, salary FROM (
    SELECT name, dept_id, salary,
           RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rnk
    FROM employees WHERE dept_id IS NOT NULL
) t WHERE rnk = 1;
```
Arun (1), Rahul (2), Meena (3)
</details>

**38. 3rd highest distinct salary.**
<details><summary>Answer</summary>

```sql
SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 2;
```
75000
</details>

**39. Rank all employees by salary with DENSE_RANK.**
<details><summary>Answer</summary>

```sql
SELECT name, salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk FROM employees;
```
Karthik and Divya both 5, Sneha 6
</details>

**40. Running total of salary in order of hire date.**
<details><summary>Answer</summary>

```sql
SELECT name, hire_date, SUM(salary) OVER (ORDER BY hire_date) AS running_total
FROM employees;
```
Ends at 625000
</details>

**41. Each employee's salary and the difference from the highest salary in their department.**
<details><summary>Answer</summary>

```sql
SELECT name, dept_id, salary,
       MAX(salary) OVER (PARTITION BY dept_id) - salary AS gap_to_top
FROM employees;
```
</details>

**42. Departments where every employee earns more than 50000.**
<details><summary>Answer</summary>

```sql
SELECT dept_id FROM employees
WHERE dept_id IS NOT NULL
GROUP BY dept_id
HAVING MIN(salary) > 50000;
```
1 (Engineering)
</details>

**43. Employees who earn the same salary as someone else.**
<details><summary>Answer</summary>

```sql
SELECT name, salary FROM employees
WHERE salary IN (SELECT salary FROM employees GROUP BY salary HAVING COUNT(*) > 1);
```
Karthik, Divya
</details>

**44. Full hierarchy under Rahul (emp 5) using a recursive CTE.**
<details><summary>Answer</summary>

```sql
WITH RECURSIVE team AS (
    SELECT emp_id, name, 0 AS lvl FROM employees WHERE emp_id = 5
    UNION ALL
    SELECT e.emp_id, e.name, t.lvl + 1
    FROM employees e JOIN team t ON e.manager_id = t.emp_id
)
SELECT * FROM team;
```
Rahul 0, Sneha 1, Vijay 1
</details>

**45. Percentage of total company salary paid to each department.**
<details><summary>Answer</summary>

```sql
SELECT dept_id,
       SUM(salary) AS total,
       ROUND(100 * SUM(salary) / (SELECT SUM(salary) FROM employees), 2) AS pct
FROM employees
GROUP BY dept_id;
```
1 → 45.60, 2 → 28.80, 3 → 17.60, NULL → 8.00
</details>

**46. For each project: name, team size, and lead's name.**
<details><summary>Answer</summary>

```sql
SELECT p.project_name,
       COUNT(ep.emp_id) AS team_size,
       MAX(CASE WHEN ep.role = 'Lead' THEN e.name END) AS lead_name
FROM projects p
LEFT JOIN emp_projects ep ON p.project_id = ep.project_id
LEFT JOIN employees e ON ep.emp_id = e.emp_id
GROUP BY p.project_id, p.project_name;
```
CRM Revamp 2 Arun · Mobile App 3 NULL · Sales Portal 2 Rahul · Hiring Tool 1 Meena · Chatbot 0 NULL
</details>

**47. Pivot: male and female count per department name in columns.**
<details><summary>Answer</summary>

```sql
SELECT d.dept_name,
       SUM(CASE WHEN e.gender = 'M' THEN 1 ELSE 0 END) AS male,
       SUM(CASE WHEN e.gender = 'F' THEN 1 ELSE 0 END) AS female
FROM departments d LEFT JOIN employees e ON d.dept_id = e.dept_id
GROUP BY d.dept_name;
```
Engineering 2/2, Sales 2/1, HR 1/1, Support 0/0
</details>

**48. Employee hired most recently in each department.**
<details><summary>Answer</summary>

```sql
SELECT name, dept_id, hire_date FROM (
    SELECT name, dept_id, hire_date,
           ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY hire_date DESC) AS rn
    FROM employees WHERE dept_id IS NOT NULL
) t WHERE rn = 1;
```
Divya (1), Vijay (2), Suresh (3)
</details>

**49. Gap in days between each hire and the previous hire.**
<details><summary>Answer</summary>

```sql
SELECT name, hire_date,
       DATEDIFF(hire_date, LAG(hire_date) OVER (ORDER BY hire_date)) AS gap_days
FROM employees;
```
First row (Meena) has NULL.
</details>

**50. Departments whose average salary is higher than the overall average of department averages.**
<details><summary>Answer</summary>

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
Engineering 71250 (overall avg of averages = 62083.33)
</details>
