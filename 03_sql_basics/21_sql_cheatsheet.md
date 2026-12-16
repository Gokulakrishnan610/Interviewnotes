# 21 – SQL One-Page Cheat Sheet

## Command families
| DDL | DML | DQL | DCL | TCL |
|---|---|---|---|---|
| CREATE ALTER DROP TRUNCATE RENAME | INSERT UPDATE DELETE | SELECT | GRANT REVOKE | COMMIT ROLLBACK SAVEPOINT |

## Data types
`INT BIGINT TINYINT DECIMAL(p,s) FLOAT DOUBLE BOOLEAN` · `CHAR(n) VARCHAR(n) TEXT BLOB ENUM SET` · `DATE TIME DATETIME TIMESTAMP YEAR` · `JSON`
Money → DECIMAL · Phone → VARCHAR · created_at → TIMESTAMP

## Table
```sql
CREATE TABLE t (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL,
  email VARCHAR(100) UNIQUE,
  age INT CHECK (age >= 18),
  status VARCHAR(10) DEFAULT 'NEW',
  dept_id INT, FOREIGN KEY (dept_id) REFERENCES dept(id) ON DELETE CASCADE
);
ALTER TABLE t ADD col INT; ALTER TABLE t MODIFY col BIGINT; ALTER TABLE t RENAME COLUMN a TO b; ALTER TABLE t DROP col;
DROP TABLE t; TRUNCATE TABLE t;
```

## Rows
```sql
INSERT INTO t (a, b) VALUES (1, 'x'), (2, 'y');
UPDATE t SET a = a + 1 WHERE id = 5;
DELETE FROM t WHERE id = 5;
```

## Query skeleton + execution order
```sql
SELECT DISTINCT cols, agg(), win() OVER (PARTITION BY .. ORDER BY ..)   -- 5,6
FROM a JOIN b ON ..                                                     -- 1
WHERE row_condition                                                     -- 2
GROUP BY cols                                                           -- 3
HAVING group_condition                                                  -- 4
ORDER BY cols DESC                                                      -- 7
LIMIT n OFFSET m;                                                       -- 8
```

## Operators
`= <> != > < >= <=` · `AND OR NOT` · `IN (..)` · `BETWEEN a AND b` · `LIKE 'A%' / '_a%'` · `IS NULL` · `EXISTS` · `ANY / ALL`

## Functions
| String | Number | Date | Null |
|---|---|---|---|
| UPPER LOWER LENGTH CHAR_LENGTH CONCAT SUBSTRING LEFT RIGHT TRIM REPLACE INSTR | ROUND CEIL FLOOR ABS MOD POWER | NOW CURDATE YEAR MONTH DAY DATEDIFF DATE_ADD DATE_FORMAT TIMESTAMPDIFF | IFNULL COALESCE NULLIF |

Aggregates: `COUNT(*) COUNT(col) SUM AVG MIN MAX GROUP_CONCAT` (ignore NULLs except COUNT(*))

## Joins
INNER (matches) · LEFT (all left) · RIGHT (all right) · FULL (= LEFT UNION RIGHT in MySQL) · CROSS (all combos) · SELF (table with itself)
Anti join: `LEFT JOIN .. WHERE right.id IS NULL`

## Set ops
`UNION` (dedupe) · `UNION ALL` (keep dupes, faster) · `INTERSECT` · `EXCEPT`

## Subqueries
Single-row (`=`) · Multi-row (`IN ANY ALL`) · Correlated (refers outer row) · `EXISTS` · Derived table (`FROM (..) t`) · CTE `WITH x AS (..)` · `WITH RECURSIVE`

## Window functions
`ROW_NUMBER` (1,2,3,4) · `RANK` (1,2,2,4) · `DENSE_RANK` (1,2,2,3) · `NTILE(n)` · `LAG/LEAD` · `FIRST_VALUE` · `SUM() OVER (ORDER BY ..)` running total

## CASE
```sql
CASE WHEN x > 10 THEN 'A' WHEN x > 5 THEN 'B' ELSE 'C' END
```

## Objects
VIEW (saved query) · INDEX (B+ tree, faster reads, slower writes) · PROCEDURE (`CALL`) · FUNCTION (returns 1 value, used in SELECT) · TRIGGER (auto on INSERT/UPDATE/DELETE; OLD/NEW) · EVENT (scheduled)

## Transactions
`START TRANSACTION; ... COMMIT; / ROLLBACK;` · `SAVEPOINT s; ROLLBACK TO s;`
ACID = Atomicity, Consistency, Isolation, Durability
Isolation: READ UNCOMMITTED < READ COMMITTED < REPEATABLE READ (MySQL default) < SERIALIZABLE

## Must-remember differences
| A | vs | B |
|---|---|---|
| DELETE (DML, WHERE, rollback) | | TRUNCATE (DDL, all rows, fast, resets id) / DROP (removes table) |
| WHERE (rows, before grouping) | | HAVING (groups, after grouping) |
| UNION (dedupe) | | UNION ALL |
| CHAR (fixed) | | VARCHAR (variable) |
| PRIMARY KEY (1, no NULL, clustered) | | UNIQUE (many, NULL ok) |
| RANK (gaps) | | DENSE_RANK (no gaps) |
| IN | | EXISTS (stops at first match, NULL-safe for NOT) |
| JOIN (columns) | | UNION (rows) |
| Procedure | | Function |
| Clustered index | | Non-clustered index |
| View | | Table |
