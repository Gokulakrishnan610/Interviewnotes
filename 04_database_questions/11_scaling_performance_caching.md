# 11 – Scaling, Performance and Caching

## 1. Vertical vs horizontal scaling
| | Vertical (scale up) | Horizontal (scale out) |
|---|---|---|
| How | Bigger machine (CPU, RAM, SSD) | More machines |
| Code changes | None | Replication / sharding logic |
| Limit | Hardware ceiling, cost grows fast | Practically unlimited |
| Failure | Single point of failure | Redundancy |

## 2. Scaling ladder (do these in order)
```mermaid
flowchart TD
    A[1. Fix queries + indexes<br/>EXPLAIN, slow query log] --> B[2. Connection pooling]
    B --> C[3. Cache hot reads<br/>Redis]
    C --> D[4. Vertical scaling]
    D --> E[5. Read replicas]
    E --> F[6. Partition / archive old data]
    F --> G[7. Async writes via queue]
    G --> H[8. Shard]
```

## 3. Connection pooling
Opening a DB connection is expensive (TCP + auth + memory per connection).
A **pool** keeps N open connections and lends them to requests.
- Java: **HikariCP** (default in Spring Boot), Apache DBCP.
- MySQL side: `max_connections`; too many app servers × pool size → "Too many connections".
- Pool size rule of thumb: small (≈ CPU cores × 2 + disks), not hundreds.

## 4. Caching

### Where
Browser → CDN → App in-memory (Caffeine) → Distributed cache (Redis / Memcached) → DB buffer pool.

### Patterns
| Pattern | Read | Write | Pros / cons |
|---|---|---|---|
| **Cache-aside (lazy loading)** – most common | App checks cache → miss → read DB → put in cache | Write DB, **delete** cache key | Simple; first read is slow; possible stale window |
| **Read-through** | Cache itself loads from DB on miss | – | Cleaner app code |
| **Write-through** | – | Write cache + DB synchronously | Cache always fresh; slower writes |
| **Write-behind (write-back)** | – | Write cache, flush to DB later | Fast writes; risk of data loss |
| **Write-around** | – | Write DB only, cache filled on read | Avoids caching rarely-read data |

```mermaid
sequenceDiagram
    participant App
    participant Cache as Redis
    participant DB
    App->>Cache: GET user:42
    Cache-->>App: miss
    App->>DB: SELECT * FROM users WHERE id=42
    DB-->>App: row
    App->>Cache: SET user:42 (TTL 10 min)
```

### Cache problems
| Problem | Meaning | Fix |
|---|---|---|
| **Stale data** | Cache differs from DB | TTL, delete-on-write, events (CDC) |
| **Cache stampede / thundering herd** | Hot key expires → thousands hit DB together | Lock/single-flight, early refresh, random TTL jitter |
| **Cache penetration** | Requests for keys that don't exist always miss | Cache "null" results briefly, Bloom filter |
| **Cache avalanche** | Many keys expire at the same time / cache down | Random TTLs, replicated cache, circuit breaker |
| **Hot key** | One key gets huge traffic | Local cache copy, key replication |

Eviction policies: **LRU** (least recently used), LFU, FIFO, TTL.

## 5. Other performance techniques
- **Read/write splitting** – writes to primary, reads to replicas.
- **Batching** – multi-row INSERT, bulk updates.
- **Async processing** – put heavy writes into a queue (Kafka/RabbitMQ), process in background.
- **Materialized/summary tables** – pre-computed counts for dashboards.
- **Archiving** – move old rows to cold storage; keep hot table small.
- **Denormalization** – fewer joins for hot reads.
- **CQRS** – separate write model (normalized SQL) and read model (denormalized, search index).
- **Avoid N+1** – fetch related rows with one JOIN / `IN` query (ORM eager fetching).
- **Pagination** – keyset instead of big OFFSET.
- **Right data types** – smaller rows → more rows per page → fewer disk reads.

## 6. Monitoring metrics
QPS, p95/p99 latency, slow queries, connections in use, buffer pool hit ratio, replication lag, lock waits/deadlocks, disk IOPS, CPU.

## OLTP vs OLAP
| | OLTP | OLAP |
|---|---|---|
| Purpose | Day-to-day transactions | Analytics, reports |
| Queries | Short, many, by key | Long, few, scan + aggregate |
| Schema | Normalized | Denormalized (star/snowflake) |
| Storage | Row-oriented (MySQL) | Column-oriented (Redshift, BigQuery, ClickHouse) |
| Example | Place an order | Monthly revenue by region |

ETL/ELT moves data from OLTP → data warehouse.

## Questions
1. **Your DB CPU is at 95%. What do you check?** Slow query log, `SHOW PROCESSLIST`, EXPLAIN top queries, missing indexes, sudden traffic, lock contention.
2. **How do you scale reads?** Indexes → cache → read replicas.
3. **How do you scale writes?** Batching, async queues, vertical scaling, partitioning, sharding.
4. **What is connection pooling and why?** Reuse open connections; avoids expensive connect per request and limits DB load.
5. **How do you keep cache consistent with DB?** Cache-aside with delete-on-write + TTL; for strict needs, CDC (binlog → invalidate).
6. **Why delete the cache key instead of updating it on write?** Avoids race conditions where an older value overwrites a newer one; next read reloads fresh data.
