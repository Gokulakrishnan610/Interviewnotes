# 03 – DDL: CREATE, ALTER, DROP, TRUNCATE, RENAME

DDL changes the **structure** (schema), not the rows. In MySQL every DDL statement **auto-commits**.

## 1. CREATE

```sql
CREATE DATABASE shop;
CREATE DATABASE IF NOT EXISTS shop;     -- no error if it exists
USE shop;

CREATE TABLE products (
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    name       VARCHAR(100) NOT NULL,
    price      DECIMAL(10,2) NOT NULL,
    stock      INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

Syntax pattern:
```
CREATE TABLE table_name (
    column_name  DATA_TYPE  [constraints],
    ...
    [table-level constraints]
);
```

### Copy a table
```sql
CREATE TABLE emp_backup AS SELECT * FROM employees;           -- structure + data (no keys/indexes)
CREATE TABLE emp_empty  AS SELECT * FROM employees WHERE 1=0; -- structure only
CREATE TABLE emp_clone  LIKE employees;                       -- exact structure WITH indexes, no data
```

## 2. ALTER – change an existing table

```sql
-- add a column
ALTER TABLE products ADD COLUMN category VARCHAR(50);
ALTER TABLE products ADD COLUMN sku VARCHAR(20) AFTER name;   -- at a position
ALTER TABLE products ADD COLUMN code INT FIRST;

-- change type / constraint of a column (same name)
ALTER TABLE products MODIFY COLUMN name VARCHAR(150) NOT NULL;

-- rename + change type together
ALTER TABLE products CHANGE COLUMN stock quantity INT DEFAULT 0;

-- rename only (MySQL 8)
ALTER TABLE products RENAME COLUMN quantity TO qty;

-- drop a column
ALTER TABLE products DROP COLUMN code;

-- constraints
ALTER TABLE products ADD CONSTRAINT uq_sku UNIQUE (sku);
ALTER TABLE products ADD CONSTRAINT chk_price CHECK (price > 0);
ALTER TABLE products DROP INDEX uq_sku;           -- unique constraint is an index in MySQL
ALTER TABLE products ALTER COLUMN qty SET DEFAULT 10;

-- rename the table
ALTER TABLE products RENAME TO items;
```

### How the table changes

`ALTER TABLE products ADD COLUMN category VARCHAR(50);` adds a column, and old rows get NULL in it:

<div class="io">
<div>

**Before**

| product_id | name | price | stock |
|---|---|---|---|
| 1 | Pen | 10 | 100 |
| 2 | Book | 50 | 40 |
| 3 | Bag | 800 | 5 |

</div>
<div>

**After**

| product_id | name | price | stock | category |
|---|---|---|---|---|
| 1 | Pen | 10 | 100 | NULL |
| 2 | Book | 50 | 40 | NULL |
| 3 | Bag | 800 | 5 | NULL |

</div>
</div>

`ALTER TABLE products CHANGE COLUMN stock quantity INT DEFAULT 0;` renames the column and keeps the data:

<div class="io">
<div>

**Before**

| product_id | name | price | stock | category |
|---|---|---|---|---|
| 1 | Pen | 10 | 100 | NULL |
| 2 | Book | 50 | 40 | NULL |
| 3 | Bag | 800 | 5 | NULL |

</div>
<div>

**After**

| product_id | name | price | quantity | category |
|---|---|---|---|---|
| 1 | Pen | 10 | 100 | NULL |
| 2 | Book | 50 | 40 | NULL |
| 3 | Bag | 800 | 5 | NULL |

</div>
</div>

`ALTER TABLE products DROP COLUMN category;` removes the column and everything in it:

<div class="io">
<div>

**Before**

| product_id | name | price | quantity | category |
|---|---|---|---|---|
| 1 | Pen | 10 | 100 | NULL |
| 2 | Book | 50 | 40 | NULL |
| 3 | Bag | 800 | 5 | NULL |

</div>
<div>

**After**

| product_id | name | price | quantity |
|---|---|---|---|
| 1 | Pen | 10 | 100 |
| 2 | Book | 50 | 40 |
| 3 | Bag | 800 | 5 |

</div>
</div>

| Clause | Use |
|---|---|
| `ADD` | new column / constraint |
| `MODIFY` | change type/constraints, keep name |
| `CHANGE` | rename **and** redefine |
| `RENAME COLUMN` | rename only |
| `DROP` | remove column / constraint / index |

## 3. RENAME
```sql
RENAME TABLE items TO products;
```

## 4. DROP – delete the object completely
```sql
DROP TABLE products;              -- structure + data + indexes gone
DROP TABLE IF EXISTS products;
DROP DATABASE shop;
```

## 5. TRUNCATE – delete ALL rows, keep the structure
```sql
TRUNCATE TABLE products;          -- fast, resets AUTO_INCREMENT to 1
```

## DELETE vs TRUNCATE vs DROP (top-5 interview question)

| | DELETE | TRUNCATE | DROP |
|---|---|---|---|
| Type | DML | DDL | DDL |
| Removes | Selected rows (`WHERE`) or all | All rows | Whole table (structure + data) |
| WHERE allowed | Yes | No | No |
| Rollback | Yes (in a transaction) | No (MySQL auto-commits) | No |
| Speed | Slow (row by row, logged) | Fast (deallocates pages) | Fast |
| Triggers fire | Yes | No | No |
| AUTO_INCREMENT | Continues | Resets | Gone |
| Table exists after | Yes | Yes | No |
| With FK references | Allowed (if rows not referenced) | Fails if table referenced by FK | Fails if referenced |

### Same table, three commands

<div class="io">
<div>

**Start: `products`**

| product_id | name | price | stock |
|---|---|---|---|
| 1 | Pen | 10 | 100 |
| 2 | Book | 50 | 40 |
| 3 | Bag | 800 | 5 |

</div>
<div>

**After `DELETE FROM products WHERE product_id = 2`**

| product_id | name | price | stock |
|---|---|---|---|
| 1 | Pen | 10 | 100 |
| 3 | Bag | 800 | 5 |

</div>
<div>

**After `TRUNCATE TABLE products`** (empty, table still there)

| product_id | name | price | stock |
|---|---|---|---|

</div>
<div>

**After `DROP TABLE products`**

`SELECT * FROM products;`

```text
ERROR 1146 (42S02): Table 'company.products' doesn't exist
```

</div>
</div>

Now insert a new row `('Pencil', 5, 200)`. DELETE continues the id, TRUNCATE starts again from 1:

<div class="io">
<div>

**After DELETE + INSERT**

| product_id | name | price | stock |
|---|---|---|---|
| 1 | Pen | 10 | 100 |
| 3 | Bag | 800 | 5 |
| 4 | Pencil | 5 | 200 |

</div>
<div>

**After TRUNCATE + INSERT**

| product_id | name | price | stock |
|---|---|---|---|
| 1 | Pencil | 5 | 200 |

</div>
</div>

```
DELETE    → erase some/all lines in a notebook (you can undo)
TRUNCATE  → tear out all pages, keep the cover
DROP      → throw the notebook away
```

## Practice
1. Create table `students(id, name, marks)` with id auto increment.
   ```sql
   CREATE TABLE students (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(50) NOT NULL, marks INT);
   ```
2. Add column `email` after `name`.
   ```sql
   ALTER TABLE students ADD COLUMN email VARCHAR(100) AFTER name;
   ```
3. Make `marks` between 0 and 100.
   ```sql
   ALTER TABLE students ADD CONSTRAINT chk_marks CHECK (marks BETWEEN 0 AND 100);
   ```
4. Rename `marks` to `score`.
   ```sql
   ALTER TABLE students RENAME COLUMN marks TO score;
   ```
5. Remove all rows but keep the table.
   ```sql
   TRUNCATE TABLE students;
   ```
