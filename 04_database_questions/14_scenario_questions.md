# 14 – Scenario Questions ("What will you do if…")

Each answer follows: **diagnose → fix (cheapest first) → trade-off.**

---

### 1. A query that took 50 ms now takes 10 s. What do you do?
- Run `EXPLAIN` → check for a full table scan (`type = ALL`) or a different index being chosen.
- Data grew? Index missing or dropped? Statistics stale (`ANALYZE TABLE`)? Query changed (function on column)?
- Lock waits? (`SHOW PROCESSLIST`, `performance_schema.data_lock_waits`).
- Fix: add/adjust a composite index, rewrite the query, update stats. Verify with EXPLAIN ANALYZE.

### 2. The orders table has 500 million rows and reports are slow.
- Partition by date (pruning + drop old partitions).
- Archive old orders to a history table / cold storage.
- Summary tables (daily totals) refreshed by a job.
- Move reporting to a **read replica** or a **data warehouse** (OLAP, columnar).

### 3. The app is read-heavy (95% reads) and DB CPU is high.
Indexes → cache hot data in Redis (cache-aside) → read replicas with read/write splitting. Handle replica lag for read-your-own-writes.

### 4. The app is write-heavy (IoT sensors, 1 lakh inserts/sec).
Batch inserts, async ingestion via Kafka, minimal indexes on the write table, partition by time, or use a write-optimised store (Cassandra / time-series DB). Shard by device_id.

### 5. Two users update the same record at the same time; one change gets lost.
Lost update. Fix with optimistic locking (`version` column) for forms, or `SELECT ... FOR UPDATE` for high contention, or atomic `UPDATE x = x + 1`.

### 6. Two people book the last seat.
`UNIQUE(show_id, seat_no)` → second insert fails → show "seat taken". Or lock the seat row with `FOR UPDATE`. Add a short "hold" with expiry for payment time.

### 7. Users see old data right after updating their profile.
Replication lag. Read from primary for that user for N seconds after a write, or session-sticky reads, or wait for the replica to catch up (GTID).

### 8. Deadlock errors in production.
Read `SHOW ENGINE INNODB STATUS`, find the conflicting statements, lock rows in a consistent order, shorten transactions, add indexes so fewer rows are locked, add retry logic.

### 9. The primary DB server crashes.
Automatic failover promotes a replica (orchestrator / Group Replication / RDS Multi-AZ). App reconnects via proxy/DNS. Check for lost async transactions; fence the old primary to avoid split brain.

### 10. Someone ran `DELETE` without `WHERE` in production.
Stop the app if needed → restore last backup on a separate server → replay binlog until just before the DELETE (PITR) → copy rows back. Prevention: safe-update mode, least privilege, reviews, delayed replica.

### 11. A table needs a new column but it has 200 million rows and can't go down.
MySQL 8 `ALGORITHM=INSTANT` for adding columns; otherwise online schema change tools (**gh-ost**, **pt-online-schema-change**) that copy the table in the background and swap. Do it in off-peak hours, backward-compatible migration (expand → migrate → contract).

### 12. Your DB is running out of disk.
Find biggest tables (`information_schema.tables`), purge/archive old data, drop unused indexes, rotate/purge binlogs, compress (`ROW_FORMAT=COMPRESSED`), add storage, partition + drop old partitions.

### 13. "Too many connections" errors.
App opens connections without closing / pool too large × many app instances. Fix: connection pooling (HikariCP) with sane size, close resources (try-with-resources), find connection leaks, ProxySQL in front, raise `max_connections` only as a last step.

### 14. Pagination is slow on page 10,000.
`LIMIT 20 OFFSET 200000` reads and discards 200k rows. Use keyset pagination: `WHERE id < :last_seen_id ORDER BY id DESC LIMIT 20`.

### 15. Search by name with `LIKE '%kumar%'` is slow.
Leading wildcard can't use a B-tree index. Use a FULLTEXT index or Elasticsearch. If prefix search is enough, `LIKE 'kumar%'` with an index.

### 16. Need a unique ID across 10 shards.
Snowflake ID (41-bit timestamp + machine id + sequence), UUID v7/ULID, or allocate ID ranges per shard. Avoid AUTO_INCREMENT per shard (collisions) unless using offsets (`auto_increment_increment`, `auto_increment_offset`).

### 17. One shard is overloaded (hotspot).
Find the hot key/tenant. Split the shard, move the big tenant to its own shard (directory-based routing), add a hash/salt to the key, cache hot reads.

### 18. You must move from one DB to another (MySQL → PostgreSQL) with no downtime.
Dual-write or CDC (Debezium reading binlog) to keep the new DB in sync → backfill old data → verify (checksums, shadow reads) → switch reads → switch writes → keep rollback path.

### 19. A report query blocks normal transactions.
Run reports on a replica, use READ COMMITTED / consistent snapshot reads (no locking reads), break into smaller batches, schedule off-peak.

### 20. Order placed but payment service failed (microservices).
Saga: mark order PAYMENT_FAILED, release stock (compensation), retry payment with idempotency key. Use outbox pattern so events aren't lost.

### 21. Count of likes on a viral post is slow and causes lock contention.
Don't `UPDATE post SET likes = likes + 1` for every like on the same row. Use Redis `INCR`, or sharded counters (N counter rows, sum them), flush to DB periodically.

### 22. Duplicate rows got inserted due to retries.
Add a UNIQUE constraint on the natural key / idempotency key; use `INSERT ... ON DUPLICATE KEY UPDATE`; clean existing duplicates with ROW_NUMBER.

### 23. You need to store a user's changing settings with different keys per user.
JSON column (MySQL JSON + generated column index for searched keys) or a key-value table `(user_id, key, value)`.

### 24. You need full history of every price change.
History table with `valid_from/valid_to` (SCD Type 2) or audit trigger; never overwrite.

### 25. The application does 101 queries to show a page of 100 orders.
N+1 problem. Fetch customers with one JOIN or `WHERE id IN (...)`; ORM eager loading / batch fetching.

### 26. Data must not leave India (compliance) but users are global.
Geo-sharding / regional databases with data-residency rules; route by user's region.

### 27. Cache and DB show different values.
Cache-aside: on write, update DB then **delete** the cache key; TTL as safety net; for strict consistency use CDC-based invalidation. Avoid "update cache then DB" ordering races.

### 28. Index on `status` column isn't helping.
Low cardinality (few values). Use a composite index (`status, created_at`) matching the query, or partial index (PostgreSQL), or the optimizer correctly prefers a scan.

### 29. Daily batch job updating 10 million rows locks the table for hours.
Update in chunks of 1–10k rows with commits in between (by primary key ranges), sleep between chunks, run off-peak, ensure WHERE uses an index.

### 30. How would you design the DB for Zoho-like multi-tenant CRM with 1 lakh organisations?
Shared schema with `org_id` in every table and as leading index column; shard by `org_id` with a directory service (org → shard); big orgs on dedicated shards; replicas per shard; Redis cache; custom fields via JSON/EAV; per-tenant backups/exports; strict org-level access checks in the data layer.
