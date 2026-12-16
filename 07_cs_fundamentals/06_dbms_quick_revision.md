# 06 – DBMS Quick Revision

The full notes are in [SQL basics](../03_sql_basics/README.md) and [Database concepts](../04_database_questions/README.md). This page is the **one-page summary** for the last hour before an interview.

## Core ideas

| Topic | One-line answer | Full note |
|---|---|---|
| DBMS vs RDBMS | RDBMS stores data in related tables with keys and SQL | [DBMS fundamentals](../04_database_questions/01_dbms_fundamentals.md) |
| Keys | Primary (unique + not null), candidate, alternate, foreign (refers to another table's PK), composite, super key | [Constraints and keys](../03_sql_basics/04_constraints_and_keys.md) |
| ER model | Entities, attributes, relationships (1:1, 1:N, M:N → junction table) | [ER model](../04_database_questions/02_er_model_and_relationships.md) |
| Normalization | Remove redundancy: 1NF atomic values, 2NF no partial dependency, 3NF no transitive dependency, BCNF every determinant is a key | [Normalization](../04_database_questions/03_normalization.md) |
| ACID | Atomicity, Consistency, Isolation, Durability | [Transactions](../04_database_questions/04_transactions_acid_isolation.md) |
| Isolation levels | Read uncommitted → read committed → repeatable read → serializable; fix dirty, non-repeatable and phantom reads | same |
| Locking | Shared vs exclusive locks, deadlocks, optimistic (version column) vs pessimistic (`SELECT ... FOR UPDATE`) | [Concurrency](../04_database_questions/05_concurrency_locking_deadlocks.md) |
| Indexes | B+ tree for fast lookups; clustered (data order) vs non-clustered; slower writes | [Indexing](../04_database_questions/06_indexing_internals.md) |
| Replication / sharding | Copies for reads and safety / split data across servers | [Replication](../04_database_questions/07_replication.md), [Sharding](../04_database_questions/08_sharding_and_partitioning.md) |
| CAP | In a network partition choose Consistency or Availability | [CAP](../04_database_questions/09_cap_theorem_and_consistency.md) |
| SQL vs NoSQL | Fixed schema + joins + ACID vs flexible schema + horizontal scale | [SQL vs NoSQL](../04_database_questions/10_sql_vs_nosql.md) |

## SQL you must write without thinking
```sql
-- Second highest salary
SELECT MAX(salary) FROM employee WHERE salary < (SELECT MAX(salary) FROM employee);

-- Nth highest with a window function
SELECT salary FROM (
  SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS r FROM employee
) t WHERE r = 3;

-- Duplicate emails
SELECT email, COUNT(*) FROM users GROUP BY email HAVING COUNT(*) > 1;

-- Employees earning more than their manager (self join)
SELECT e.name FROM employee e JOIN employee m ON e.manager_id = m.id WHERE e.salary > m.salary;

-- Department-wise highest paid
SELECT dept, name, salary FROM (
  SELECT dept, name, salary, RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS r FROM employee
) t WHERE r = 1;
```

More in [Classic interview queries](../03_sql_basics/20_classic_interview_queries.md).

## Quick comparisons
- **DELETE vs TRUNCATE vs DROP:** remove chosen rows (logged, can roll back, fires triggers) vs remove all rows fast (resets identity) vs remove the table itself.
- **WHERE vs HAVING:** filter rows before grouping vs filter groups after.
- **UNION vs UNION ALL:** removes duplicates (slower) vs keeps them.
- **INNER vs LEFT JOIN:** only matches vs all left rows + matches (NULLs where none).
- **Primary key vs unique key:** one per table and not null vs many allowed and (usually) one NULL allowed.
- **View vs materialized view:** saved query run each time vs stored result refreshed on demand.
- **Stored procedure vs function:** can do anything, called with `CALL` vs returns a value, usable inside SQL.
- **Clustered vs non-clustered index:** the table's rows are sorted by it (one per table) vs a separate structure pointing to rows (many).

## Order of execution
`FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT`. That's why a column alias from `SELECT` can't be used in `WHERE`. Details: [Query execution order](../03_sql_basics/18_query_execution_order.md).
