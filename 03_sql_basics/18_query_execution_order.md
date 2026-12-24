# 18 – Order of Execution of a SQL Query

You **write** a query in one order, but the database **runs** it in another.

```
WRITTEN ORDER                     EXECUTION ORDER
-------------                     ---------------
SELECT                            1. FROM / JOIN     – pick tables, combine them
FROM                              2. WHERE           – filter rows
JOIN ... ON                       3. GROUP BY        – make groups
WHERE                             4. HAVING          – filter groups
GROUP BY                          5. SELECT          – compute columns, aliases, window functions
HAVING                            6. DISTINCT        – remove duplicates
ORDER BY                          7. ORDER BY        – sort
LIMIT                             8. LIMIT / OFFSET  – cut rows
```

```mermaid
flowchart LR
    A[FROM / JOIN] --> B[WHERE] --> C[GROUP BY] --> D[HAVING] --> E[SELECT] --> F[DISTINCT] --> G[ORDER BY] --> H[LIMIT]
```

## Walk-through
```sql
SELECT d.dept_name, COUNT(*) AS cnt
FROM employees e
JOIN departments d ON e.dept_id = d.dept_id
WHERE e.salary > 50000
GROUP BY d.dept_name
HAVING COUNT(*) >= 2
ORDER BY cnt DESC
LIMIT 1;
```

### Input tables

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

### Step 1: FROM + JOIN
Each employee gets a department name. 9 rows; Anitha is dropped (no department).

| name | salary | dept_name |
|---|---|---|
| Arun | 90000 | Engineering |
| Priya | 75000 | Engineering |
| Karthik | 60000 | Engineering |
| Divya | 60000 | Engineering |
| Rahul | 80000 | Sales |
| Sneha | 55000 | Sales |
| Vijay | 45000 | Sales |
| Meena | 70000 | HR |
| Suresh | 40000 | HR |

### Step 2: WHERE salary > 50000
Vijay (45000) and Suresh (40000) are removed. 7 rows.

| name | salary | dept_name |
|---|---|---|
| Arun | 90000 | Engineering |
| Priya | 75000 | Engineering |
| Karthik | 60000 | Engineering |
| Divya | 60000 | Engineering |
| Rahul | 80000 | Sales |
| Sneha | 55000 | Sales |
| Meena | 70000 | HR |

### Step 3: GROUP BY dept_name
The 7 rows become 3 groups.

| group | rows in the group | COUNT(\*) |
|---|---|---|
| Engineering | Arun, Priya, Karthik, Divya | 4 |
| Sales | Rahul, Sneha | 2 |
| HR | Meena | 1 |

### Step 4: HAVING COUNT(*) >= 2
HR has only 1 row, so the HR group is removed.

| group | COUNT(\*) |
|---|---|
| Engineering | 4 |
| Sales | 2 |

### Step 5: SELECT, then ORDER BY cnt DESC
Only now does the alias `cnt` exist, so ORDER BY can use it.

| dept_name | cnt |
|---|---|
| Engineering | 4 |
| Sales | 2 |

### Step 6: LIMIT 1
The final output:

| dept_name | cnt |
|---|---|
| Engineering | 4 |

## Consequences (why interviewers ask this)
| Question | Answer from the order |
|---|---|
| Why can't I use a SELECT alias in WHERE? | WHERE runs **before** SELECT, the alias doesn't exist yet. |
| Why CAN I use the alias in ORDER BY? | ORDER BY runs **after** SELECT. |
| Why can't I use `COUNT(*)` in WHERE? | Groups don't exist yet at WHERE; use HAVING. |
| Why can't I use `ROW_NUMBER()` in WHERE? | Window functions are computed in SELECT; wrap in subquery/CTE. |
| Is it better to filter in WHERE or HAVING? | WHERE – it removes rows earlier, so less work for GROUP BY. |

(MySQL is lenient and allows aliases in HAVING and GROUP BY – standard SQL doesn't.)

> The optimizer may physically reorder things (e.g. push filters down, use an index), but the
> **result** is always as if this logical order was followed.
