# 15 – Rapid-Fire Q&A (last-day revision)

## Basics
1. **DBMS?** Software to store/manage data with integrity, concurrency, recovery.
2. **RDBMS?** DBMS with data in related tables + SQL.
3. **Schema vs instance?** Design vs data at a moment.
4. **Degree vs cardinality?** Columns vs rows.
5. **Tuple?** A row.
6. **Data dictionary?** Metadata store (`information_schema`).
7. **Logical vs physical data independence?** Change logical schema without changing apps / change storage without changing logical schema.
8. **DDL/DML/DQL/DCL/TCL?** Structure / data / read / permissions / transactions.
9. **Why InnoDB?** Transactions, FKs, row locks, crash recovery.
10. **OLTP vs OLAP?** Transactions vs analytics.

## Keys & constraints
11. **Primary key?** Unique + not null row identifier, one per table.
12. **Candidate key?** Minimal unique set of columns.
13. **Super key?** Any unique set of columns.
14. **Alternate key?** Candidate key not chosen as PK.
15. **Composite key?** Key with 2+ columns.
16. **Foreign key?** Refers to a key in another table.
17. **Surrogate vs natural key?** Artificial id vs real-world unique value.
18. **PK vs UNIQUE?** PK no NULL, one per table, clustered; UNIQUE allows NULL, many.
19. **Can FK be NULL?** Yes.
20. **ON DELETE CASCADE?** Deleting parent deletes children.
21. **Referential integrity?** FK values must exist in parent.
22. **Entity integrity?** PK not null.

## SQL
23. **DELETE vs TRUNCATE vs DROP?** Rows (rollback) / all rows fast / whole table.
24. **WHERE vs HAVING?** Rows before grouping / groups after.
25. **UNION vs UNION ALL?** Dedupe vs keep duplicates.
26. **CHAR vs VARCHAR?** Fixed vs variable.
27. **INNER vs LEFT JOIN?** Matches only vs all left rows.
28. **Self join?** Table joined to itself (employee–manager).
29. **Cross join rows?** m × n.
30. **Correlated subquery?** Uses outer row; runs per row.
31. **IN vs EXISTS?** Value list vs existence check; NOT EXISTS is NULL-safe.
32. **RANK vs DENSE_RANK vs ROW_NUMBER?** Gaps / no gaps / unique.
33. **CTE?** Named temp result with `WITH`.
34. **View?** Saved query / virtual table.
35. **Materialized view?** View with stored results.
36. **Stored procedure vs function?** CALL, many outputs, transactions vs one return value usable in SELECT.
37. **Trigger?** Auto-run code on INSERT/UPDATE/DELETE.
38. **COUNT(*) vs COUNT(col)?** All rows vs non-NULL values.
39. **NULL = NULL?** Unknown (not true); use IS NULL.
40. **Query execution order?** FROM → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT.

## Normalization
41. **Normalization?** Reduce redundancy and anomalies by splitting tables.
42. **Anomalies?** Insert, update, delete.
43. **1NF?** Atomic values.
44. **2NF?** No partial dependency.
45. **3NF?** No transitive dependency.
46. **BCNF?** Every determinant is a super key.
47. **4NF?** No multi-valued dependency.
48. **Functional dependency?** A determines B.
49. **Denormalization?** Adding redundancy for faster reads.
50. **Which NF in practice?** 3NF/BCNF, then denormalize selectively.

## Transactions & concurrency
51. **Transaction?** Unit of work, all or nothing.
52. **ACID?** Atomicity, Consistency, Isolation, Durability.
53. **Atomicity implemented by?** Undo log.
54. **Durability implemented by?** Redo log / WAL.
55. **Dirty read?** Reading uncommitted data.
56. **Non-repeatable read?** Same row, different value on re-read.
57. **Phantom read?** New rows appear on re-query.
58. **Isolation levels?** RU, RC, RR, Serializable.
59. **MySQL default isolation?** REPEATABLE READ.
60. **MVCC?** Multiple row versions; readers don't block writers.
61. **Shared vs exclusive lock?** Read lock vs write lock.
62. **Row vs table lock?** Fine vs coarse granularity.
63. **2PL?** Grow locks then shrink; ensures serializability.
64. **Deadlock?** Circular wait on locks.
65. **Deadlock handling?** Detection (wait-for graph) + rollback victim; prevent by lock ordering.
66. **Optimistic vs pessimistic locking?** Version check at commit vs lock upfront.
67. **Savepoint?** Partial rollback marker.
68. **Serializable schedule?** Concurrent but equivalent to a serial one.

## Indexing
69. **Index?** Structure for fast lookup (B+ tree).
70. **Why B+ tree?** Shallow, sorted, linked leaves for ranges.
71. **Clustered vs non-clustered?** Data stored in index order (1) vs separate pointer structure (many).
72. **Covering index?** Has all needed columns.
73. **Composite index rule?** Leftmost prefix.
74. **Index downsides?** Slower writes, space.
75. **When index not used?** Functions on column, leading %, type cast, low selectivity, not leftmost.
76. **EXPLAIN?** Shows query plan.
77. **Hash index?** O(1) equality only.
78. **Selectivity?** Distinct values ÷ rows.

## Scaling & distributed
79. **Vertical vs horizontal scaling?** Bigger box vs more boxes.
80. **Replication?** Copies of data on multiple servers.
81. **Master-slave?** One writer, many readers.
82. **Master-master?** Many writers; conflicts.
83. **Sync vs async replication?** Wait vs don't wait for replicas.
84. **Replication lag?** Replica behind primary.
85. **Failover?** Promote replica when primary fails.
86. **Split brain?** Two primaries; prevent with quorum/fencing.
87. **Partitioning?** Split a table into parts (same server).
88. **Horizontal vs vertical partitioning?** Rows vs columns.
89. **Sharding?** Horizontal partitioning across servers.
90. **Shard key qualities?** High cardinality, even load, query-aligned, immutable.
91. **Hotspot?** Overloaded shard.
92. **Consistent hashing?** Ring; adding node moves ~1/N keys.
93. **Global IDs?** Snowflake / UUID v7.
94. **CAP?** During partition choose consistency or availability.
95. **PACELC?** Plus latency vs consistency when no partition.
96. **BASE?** Basically available, soft state, eventual consistency.
97. **Eventual consistency?** Replicas converge over time.
98. **2PC?** Prepare + commit across DBs; blocking.
99. **Saga?** Local transactions + compensations.
100. **Outbox pattern?** Event saved in same transaction as data, published later.
101. **Quorum rule?** W + R > N for strong reads.
102. **Connection pooling?** Reuse DB connections (HikariCP).
103. **Cache-aside?** App reads cache, on miss loads DB and fills cache; on write updates DB and deletes key.
104. **Cache stampede?** Many misses at once on a hot key; use locks/jittered TTL.
105. **N+1 problem?** 1 query + N child queries; fix with JOIN/IN.
106. **CQRS?** Separate read and write models.

## NoSQL, backup, security
107. **SQL vs NoSQL?** Fixed schema + ACID + joins vs flexible schema + horizontal scale.
108. **NoSQL types?** Key-value, document, column-family, graph.
109. **Redis used for?** Cache, sessions, counters, leaderboards, pub/sub.
110. **MongoDB stores?** JSON-like documents (BSON).
111. **Cassandra good for?** Huge write throughput, time-series.
112. **Full vs incremental vs differential backup?** All / since last backup / since last full.
113. **PITR?** Restore backup + replay logs to a moment.
114. **RPO vs RTO?** Max data loss vs max downtime.
115. **Is replication a backup?** No.
116. **SQL injection?** Malicious input changing SQL; prevent with prepared statements.
117. **Store passwords how?** bcrypt/Argon2 with salt.
118. **Least privilege?** Give only required permissions.

## Theory extras
119. **Armstrong's axioms?** Reflexivity, augmentation, transitivity.
120. **Closure of X?** All columns that X determines.
121. **Candidate key test?** A minimal set whose closure is all columns.
122. **Lossless split?** The join gives exactly the old table; the common column is a key of one part.
123. **5NF?** No join dependency.
124. **Dense vs sparse index?** One entry per record vs per block.
125. **B+ tree leaf split?** Copy the middle key up; an inner node moves it up.
126. **Conflict serializable test?** Precedence graph without a cycle.
127. **Recoverable schedule?** Commit after the transaction you read from.
128. **Strict 2PL?** Keep write locks until commit.
129. **Intention lock?** A sign on the table that rows inside are locked.
130. **Timestamp protocol?** The older goes first; no waiting, so no deadlock.
131. **Validation phases?** Read, validate, write.
132. **Snapshot isolation's weak point?** Write skew.
133. **Wait-die?** The older waits, the younger is rolled back.
134. **Deferred vs immediate update?** REDO only vs UNDO and REDO.
135. **Shadow paging?** New pages plus one pointer switch; no undo, no redo.
136. **ARIES phases?** Analysis, redo, undo.
137. **CLR?** A log record for an undo step.
138. **Replica set?** One primary, several secondaries, automatic election.
139. **mongos?** The router of a sharded MongoDB cluster.
140. **Embed or reference?** Read together and small: embed. Large or growing: reference.
