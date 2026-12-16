# Database Interview Questions – Concepts + Scenarios

SQL syntax lives in `../03_sql_basics/`. This folder is about **database theory and system-level
concepts**: how databases work inside, how they scale, and how to answer "what would you do if…"
questions.

| # | File | Topics |
|---|------|--------|
| 01 | [01_dbms_fundamentals.md](01_dbms_fundamentals.md) | DBMS vs RDBMS, architecture, schema levels, data independence, keys recap |
| 02 | [02_er_model_and_relationships.md](02_er_model_and_relationships.md) | ER diagrams, entities, cardinality, ER → tables |
| 03 | [03_normalization.md](03_normalization.md) | Anomalies, functional dependency, 1NF → BCNF with worked example, denormalization |
| 04 | [04_transactions_acid_isolation.md](04_transactions_acid_isolation.md) | ACID deep dive, isolation levels, MVCC, WAL, redo/undo logs |
| 05 | [05_concurrency_locking_deadlocks.md](05_concurrency_locking_deadlocks.md) | Locks, 2PL, optimistic vs pessimistic, deadlocks |
| 06 | [06_indexing_internals.md](06_indexing_internals.md) | B-tree vs B+ tree vs hash, clustered, covering, query optimisation |
| 07 | [07_replication.md](07_replication.md) | Master-slave, multi-master, sync/async, replication lag, failover |
| 08 | [08_sharding_and_partitioning.md](08_sharding_and_partitioning.md) | Partitioning types, sharding strategies, shard key, consistent hashing, resharding |
| 09 | [09_cap_theorem_and_consistency.md](09_cap_theorem_and_consistency.md) | CAP, PACELC, BASE, consistency models, distributed transactions (2PC, Saga) |
| 10 | [10_sql_vs_nosql.md](10_sql_vs_nosql.md) | NoSQL types, when to use what |
| 11 | [11_scaling_performance_caching.md](11_scaling_performance_caching.md) | Vertical/horizontal scaling, connection pooling, caching patterns, slow-query fixing |
| 12 | [12_backup_recovery_security.md](12_backup_recovery_security.md) | Backups, PITR, RPO/RTO, SQL injection, encryption |
| 13 | [13_schema_design_problems.md](13_schema_design_problems.md) | Design tables for: e-commerce, library, chat, hotel booking, etc. |
| 14 | [14_scenario_questions.md](14_scenario_questions.md) | 30 "what will you do if…" questions with model answers |
| 15 | [15_rapid_fire_qa.md](15_rapid_fire_qa.md) | 100+ one-line Q&A for last-day revision |

## Big picture

```mermaid
flowchart TD
    A[Single DB server] -->|more reads| B[Read replicas<br/>Replication]
    A -->|faster queries| C[Indexes + query tuning]
    A -->|repeated reads| D[Cache<br/>Redis]
    B -->|data too big / too many writes| E[Partitioning]
    E -->|across machines| F[Sharding]
    F --> G[Distributed problems:<br/>CAP, consistency, 2PC/Saga]
```

**How to answer any scenario question (framework):**
1. **Clarify** – read-heavy or write-heavy? data size? consistency needed? latency target?
2. **Find the bottleneck** – CPU, disk I/O, locks, network, a slow query?
3. **Cheapest fix first** – index / rewrite query → cache → replicas → partition → shard.
4. **State trade-offs** – every fix costs something (consistency, complexity, money).
5. **Monitor** – how will you know it worked?
