# 08 – Partitioning and Sharding

## 1. Definitions

| Term | Meaning |
|---|---|
| **Partitioning** | Split one big table into smaller pieces. Usually on the **same server**. |
| **Horizontal partitioning** | Split by **rows** (orders 2023 / orders 2024) |
| **Vertical partitioning** | Split by **columns** (user_basic(id, name) + user_profile(id, bio, photo)) |
| **Sharding** | Horizontal partitioning **across multiple servers**. Each server (shard) holds a subset of rows. |

```
              Horizontal (rows)                    Vertical (columns)
 users ──► [id 1..1M] [id 1M..2M] [2M..3M]     users ──► [id,name,email] + [id,bio,photo,prefs]
```

```mermaid
flowchart TD
    App[Application] --> R[Router / shard map]
    R -->|user_id 1-1M| S1[(Shard 1)]
    R -->|user_id 1M-2M| S2[(Shard 2)]
    R -->|user_id 2M-3M| S3[(Shard 3)]
    S1 --- S1r[(replica)]
    S2 --- S2r[(replica)]
    S3 --- S3r[(replica)]
```
In practice: **each shard is also replicated**.

## 2. Partitioning inside MySQL
```sql
CREATE TABLE orders (
    order_id   BIGINT,
    order_date DATE,
    amount     DECIMAL(10,2),
    PRIMARY KEY (order_id, order_date)          -- partition column must be in every unique key
)
PARTITION BY RANGE (YEAR(order_date)) (
    PARTITION p2023 VALUES LESS THAN (2024),
    PARTITION p2024 VALUES LESS THAN (2025),
    PARTITION pmax  VALUES LESS THAN MAXVALUE
);

-- query only touches p2024 → "partition pruning"
SELECT SUM(amount) FROM orders WHERE order_date BETWEEN '2024-01-01' AND '2024-12-31';

-- drop a whole year instantly (instead of a slow DELETE)
ALTER TABLE orders DROP PARTITION p2023;
```
Types: `RANGE`, `LIST` (region IN ('south','north')), `HASH` (even spread), `KEY`.
Benefits: faster queries via pruning, easy archiving, smaller indexes per partition.

## 3. Why shard?
- Data no longer fits on one machine.
- **Write** throughput beyond one primary (replicas only scale reads).
- Isolate customers (multi-tenant SaaS – e.g. one org per shard).

**Shard only when needed** – it adds big complexity. First try: indexes, query tuning, caching, read replicas, vertical scaling, partitioning, archiving.

## 4. Sharding strategies

| Strategy | How | Pros | Cons |
|---|---|---|---|
| **Range-based** | user_id 1–1M → S1, 1M–2M → S2 | Simple, range queries easy | **Hotspots** (new users all hit the last shard) |
| **Hash-based** | `shard = hash(user_id) % N` | Even distribution | Range queries hit all shards; **changing N moves almost all data** |
| **Consistent hashing** | Keys and shards on a ring | Adding a shard moves only ~1/N of keys | More complex |
| **Directory / lookup** | A table maps key → shard | Flexible, can move single tenants | Lookup service is a bottleneck/SPOF (cache it) |
| **Geo-based** | India users → Mumbai shard | Low latency, data residency laws | Uneven load |
| **Tenant-based** | org_id → shard | Isolation per customer, easy per-tenant backup | A huge tenant can outgrow a shard |

### Consistent hashing
```
            S1
        ●───────●
      /           \       key k → hash → walk clockwise → first shard
    S4             S2      add S5 between S1 and S2 → only keys in that arc move
      \           /       virtual nodes (each server many points) → better balance
        ●───────●
            S3
```

## 5. Choosing the shard key (most important decision)
Good shard key:
1. **High cardinality** (many distinct values).
2. **Even distribution** of data **and** traffic (avoid celebrities/hot tenants on one shard).
3. **Matches the main query pattern** – most queries include it, so they hit **one** shard.
4. **Rarely changes** (changing it = moving the row).

Examples:
| App | Shard key | Why |
|---|---|---|
| Chat app | `conversation_id` | all messages of a chat on one shard |
| E-commerce orders | `customer_id` | "my orders" hits one shard |
| SaaS like Zoho CRM | `org_id` (tenant) | each company's data together |
| URL shortener | `short_code` hash | lookups by code |

Bad: `country` (few values, India gets everything), `created_at` (all new writes on one shard), `gender`.

## 6. Problems with sharding (and fixes)

| Problem | Fix |
|---|---|
| **Cross-shard joins** | Denormalize, co-locate related data on the same shard key, join in application |
| **Cross-shard transactions** | Avoid by design; else 2PC or Saga (see file 09) |
| **Global unique IDs** (AUTO_INCREMENT collides) | Snowflake IDs (timestamp + machine + sequence), UUID v7, ID-range per shard, central ticket server |
| **Hotspots** | Better key, add salt/hash, split hot shard, cache hot keys |
| **Resharding / rebalancing** | Consistent hashing, many logical shards on fewer physical servers (e.g. 1024 logical → 8 physical; move logical shards later), double-write + backfill migration |
| **Aggregations across shards** (count all users) | Scatter-gather query, or maintain separate analytics store |
| **Unique constraint across shards** (email) | A separate global lookup table (email → user_id) |
| **Operational complexity** | Use Vitess (MySQL), Citus (PostgreSQL), MongoDB/Cassandra native sharding, or managed services |

## 7. Partitioning vs Sharding vs Replication
| | Partitioning | Sharding | Replication |
|---|---|---|---|
| Data on each piece | subset | subset | **full copy** |
| Servers | usually one | many | many |
| Scales | query speed/manageability | writes + storage | reads + availability |

## Scenario
**"Your orders table has 500 crore rows and doesn't fit on one server. You shard it by `country`. After a month, one server is full and the others are empty. Why? What now?"**

- **Why:** 90% of the customers are in India, so 90% of the data went to one shard. `country` has few values and they are not equal.
- **Better key:** `customer_id` with a hash. It has crores of values and spreads evenly, and "my orders" still asks one shard.
- **What gets harder:** "total sales today" must ask all shards. Keep a separate summary table for reports.
- **Moving the data:** create many small logical shards (for example 1024) on a few servers. Later you move whole logical shards, not single rows.

## Say this in the interview
> "Partitioning splits a table into parts, usually on one server. Sharding puts the parts on different servers, so it scales writes and storage. The shard key matters most: it should have many values, spread the load evenly and appear in most queries. The cost is that joins, transactions and unique ids across shards become hard. So I shard only after indexes, caching and replicas are not enough."

A real test with a good and a bad shard key: [MongoDB sharding](10c_mongodb_basics.md).

## Questions
1. **Sharding vs partitioning?** Sharding = horizontal partitioning across machines.
2. **Horizontal vs vertical partitioning?** Rows vs columns.
3. **How do you choose a shard key?** High cardinality, even load, aligned to queries, immutable.
4. **What is a hotspot? How do you fix it?** One shard gets most traffic – rehash, split, salt keys, cache.
5. **Why is `hash % N` bad when adding servers?** Almost all keys move; use consistent hashing or fixed logical shards.
6. **How do you generate unique IDs across shards?** Snowflake / UUID v7 / per-shard ranges.
7. **How do you do a join across shards?** Avoid with co-location/denormalization; else application-side join.
8. **When should you NOT shard?** When indexes, caching, replicas, vertical scaling or partitioning are enough.
