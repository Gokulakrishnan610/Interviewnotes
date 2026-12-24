# 12 – Set Operations: UNION, UNION ALL, INTERSECT, EXCEPT

Set operators combine the **results** of two SELECTs **vertically** (more rows),
while JOINs combine tables **horizontally** (more columns).

```
 UNION           INTERSECT        EXCEPT (A − B)
 ┌───┬───┬───┐   ┌───┬───┬───┐    ┌───┬───┬───┐
 │███│███│███│   │   │███│   │    │███│   │   │
 └───┴───┴───┘   └───┴───┴───┘    └───┴───┴───┘
   A   ∩   B       A   ∩   B        A   ∩   B
```

**Rules**
1. Same **number** of columns in each SELECT.
2. Compatible **data types** in the same position.
3. Column names come from the **first** SELECT.
4. `ORDER BY` only once, at the very end.

## UNION vs UNION ALL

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

**Input: `projects`**

| project_id | project_name | dept_id |
|---|---|---|
| 101 | CRM Revamp | 1 |
| 102 | Mobile App | 1 |
| 103 | Sales Portal | 2 |
| 104 | Hiring Tool | 3 |
| 105 | Chatbot | 4 |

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

| | UNION | UNION ALL |
|---|---|---|
| Duplicates | Removed | Kept |
| Speed | Slower (needs sort/dedupe) | Faster |

```sql
SELECT dept_id FROM employees
UNION
SELECT dept_id FROM projects;
```

**Output** – 5 rows

| dept_id |
|---|
| NULL |
| 1 |
| 2 |
| 3 |
| 4 |

```sql
SELECT dept_id FROM employees
UNION ALL
SELECT dept_id FROM projects;
-- 15 rows (10 + 5), with duplicates
```

**Output** – 15 rows, first 8 shown

| dept_id |
|---|
| NULL |
| 1 |
| 1 |
| 1 |
| 1 |
| 2 |
| 2 |
| 2 |
| … |

Real use – one list of people from two tables:
```sql
SELECT name, 'Employee' AS type FROM employees
UNION ALL
SELECT dept_name, 'Department' FROM departments
ORDER BY type, name;
```

**Output** – 14 rows, first 8 shown

| name | type |
|---|---|
| Engineering | Department |
| HR | Department |
| Sales | Department |
| Support | Department |
| Anitha | Employee |
| Arun | Employee |
| Divya | Employee |
| Karthik | Employee |
| … | … |

## INTERSECT (MySQL 8.0.31+) – rows in BOTH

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

```sql
SELECT dept_id FROM employees
INTERSECT
SELECT dept_id FROM projects;
```

**Output** – 3 rows

| dept_id |
|---|
| 1 |
| 2 |
| 3 |

Older MySQL:
```sql
SELECT DISTINCT e.dept_id FROM employees e
WHERE e.dept_id IN (SELECT dept_id FROM projects);
```

**Output** – 3 rows

| dept_id |
|---|
| 1 |
| 2 |
| 3 |

## EXCEPT (MySQL 8.0.31+; called MINUS in Oracle) – in first, not in second

<div class="io">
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

```sql
SELECT dept_id FROM projects
EXCEPT
SELECT dept_id FROM employees;
-- 4   (Support has a project but no employees)
```

**Output**

| dept_id |
|---|
| 4 |

Older MySQL:
```sql
SELECT p.dept_id FROM projects p
WHERE NOT EXISTS (SELECT 1 FROM employees e WHERE e.dept_id = p.dept_id);
```

**Output**

| dept_id |
|---|
| 4 |

## JOIN vs UNION
| | JOIN | UNION |
|---|---|---|
| Combines | Columns (side by side) | Rows (one below another) |
| Needs | A related column | Same column count & types |

## Practice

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

1. All cities from departments, without duplicates → `SELECT location FROM departments UNION SELECT location FROM departments;` (or simply DISTINCT)

   **Output** – 3 rows

   | location |
   |---|
   | Chennai |
   | Mumbai |
   | Bangalore |

2. Employee ids that are in emp_projects AND are managers →
   ```sql
   SELECT emp_id FROM emp_projects
   INTERSECT
   SELECT manager_id FROM employees;
   ```

   **Output** – 4 rows

   | emp_id |
   |---|
   | 1 |
   | 2 |
   | 5 |
   | 8 |

3. Employees not on any project →
   ```sql
   SELECT emp_id FROM employees
   EXCEPT
   SELECT emp_id FROM emp_projects;
   ```

   **Output** – 3 rows

   | emp_id |
   |---|
   | 10 |
   | 7 |
   | 9 |
