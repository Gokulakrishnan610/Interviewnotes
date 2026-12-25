# 06 – Indexing Internals and Query Optimisation

(Basics + syntax: `../03_sql_basics/14_views_and_indexes.md`)

How the trees grow and shrink, step by step, and how files are organized: [File organization and B-trees](06b_file_organization_and_btrees.md).

## 1. Why disks matter
Databases read data in **pages** (InnoDB: 16 KB). The goal of an index is to read as **few pages** as possible.
A full scan of 10 million rows may read ~100k pages; an index lookup reads ~3–4.

## 2. Data structures

| Structure | Lookup | Range query | Notes |
|---|---|---|---|
| Unsorted heap | O(n) | O(n) | no index |
| Binary search tree | O(log n) | ok | too tall for disk (1 node per page read) |
| **B-tree** | O(log n) | ok | keys + data in all nodes |
| **B+ tree** | O(log n) | **excellent** | data only in leaves, leaves linked → used by MySQL, PostgreSQL, Oracle |
| Hash index | O(1) | ❌ | only `=`; MEMORY engine, InnoDB adaptive hash |
| LSM tree | fast writes | ok | Cassandra, RocksDB – write-heavy |
| Bitmap | – | – | low-cardinality columns in warehouses (Oracle) |

### B-tree vs B+ tree
| | B-tree | B+ tree |
|---|---|---|
| Data stored | internal + leaf nodes | **only leaves** |
| Internal nodes | fewer keys (data takes space) | **more keys** → shorter tree |
| Leaves linked | no | **yes** → fast range scans / ORDER BY |
| Search time | may stop early | always goes to leaf (predictable) |

With ~1000 keys per page, a B+ tree of height 3 indexes ~1 billion rows → **3 page reads**.

## 3. Clustered vs secondary index (InnoDB)
```
Clustered index (PRIMARY KEY):  leaf = the FULL ROW, ordered by PK
Secondary index (e.g. email):   leaf = (email, PK value)
                                → lookup = search secondary → get PK → search clustered ("bookmark lookup")
```
Consequences:
- Pick a **small, increasing PK** (INT/BIGINT AUTO_INCREMENT). Random UUID PK → inserts land everywhere → page splits, fragmentation, big secondary indexes. (Use ordered UUID v7 / ULID if needed.)
- **Covering index** avoids the second lookup:
```sql
CREATE INDEX idx_dept_sal ON employees(dept_id, salary);
SELECT dept_id, salary FROM employees WHERE dept_id = 1;   -- EXPLAIN Extra: Using index
```

## 4. Composite index design
Order columns by: **equality columns first, then range column, then sort column**.
```sql
-- WHERE status = 'PAID' AND created_at > '2024-01-01' ORDER BY created_at
CREATE INDEX idx ON orders(status, created_at);
```
Leftmost-prefix rule: index (a, b, c) helps `a`, `a,b`, `a,b,c` – not `b` or `c` alone.
A range on `b` stops use of `c` for seeking.

**Selectivity** = distinct values / rows. High selectivity (email) = great index; low (gender, boolean) = poor alone.

## 5. Query optimisation checklist
1. `EXPLAIN` / `EXPLAIN ANALYZE` – look for `type = ALL`, big `rows`, `Using filesort`, `Using temporary`.
2. Add indexes on WHERE / JOIN / ORDER BY columns.
3. Don't wrap indexed columns in functions: `WHERE DATE(created_at) = '2024-01-10'` → `created_at >= '2024-01-10' AND created_at < '2024-01-11'`.
4. Avoid `SELECT *` – fetch only needed columns (enables covering indexes, less I/O).
5. Avoid leading `%` in LIKE; use FULLTEXT search.
6. Replace correlated subqueries with JOIN / window functions.
7. Use `EXISTS` instead of `IN` for big subqueries; `UNION ALL` instead of `UNION` when duplicates are impossible.
8. Paginate with keyset (`WHERE id > last_id`) instead of large OFFSET.
9. Batch inserts (`INSERT ... VALUES (..), (..)`), not row-by-row.
10. Avoid N+1 queries from the app (1 query for list + N queries for details) → join or `IN (...)`.
11. Keep statistics fresh: `ANALYZE TABLE`.
12. Check the **slow query log** (`long_query_time`).

## 6. Other index ideas
- **Partial / filtered index** (PostgreSQL: `WHERE deleted = false`).
- **Functional index** (MySQL 8: `CREATE INDEX idx ON t((LOWER(email)))`).
- **Invisible index** (MySQL 8) – test dropping an index safely.
- **Full-text index** – `MATCH(title) AGAINST('database')`.
- **Spatial index** – geo data.

## Scenario
**"The login page searches users by email. With 1 crore users it takes 8 seconds. Fix it."**

1. `EXPLAIN SELECT * FROM users WHERE email = '...'` shows `type = ALL`: it reads every row.
2. Add `CREATE UNIQUE INDEX idx_email ON users(email)`. Now it reads 3 or 4 pages, and the same email can't be used twice.
3. If the code writes `WHERE LOWER(email) = ...`, the index is **not** used. Save emails in lower case, or create a functional index.
4. **Trade-off:** each new user is a little slower to insert, because the index changes too.

## Say this in the interview
> "An index is a sorted B+ tree, like the index of a book. Without it the database reads the whole table. With it, it goes down three or four levels to the row. In InnoDB the primary key index holds the full rows, and other indexes hold the primary key. I add indexes on columns used in WHERE, JOIN and ORDER BY, and check with EXPLAIN. I don't index everything, because every write must update every index."

## Questions
1. **How does an index make queries faster?** Sorted B+ tree → O(log n) page reads instead of scanning every page.
2. **Why B+ tree in databases?** Shallow (high fan-out), linked leaves for range/sort, predictable performance on disk.
3. **Why does an index slow down writes?** Every INSERT/UPDATE/DELETE must also update each index (and may split pages).
4. **What is a covering index?** Index containing all columns the query needs – no table lookup.
5. **Query uses an index on 2 rows but full scan on 2 million – why?** Optimizer estimated low selectivity (most rows match), or stale statistics.
6. **Why shouldn't you use UUID v4 as clustered PK?** Random inserts → page splits, fragmentation, larger secondary indexes.
7. **An index exists but isn't used – reasons?** Function on column, type mismatch / implicit cast, leading wildcard, not leftmost column, OR conditions, low selectivity, stale stats.
