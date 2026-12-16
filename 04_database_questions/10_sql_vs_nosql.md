# 10 – SQL vs NoSQL

## 1. Comparison
| | SQL (Relational) | NoSQL |
|---|---|---|
| Data model | Tables, rows, fixed schema | Document, key-value, column-family, graph |
| Schema | Schema-on-write (defined first) | Flexible / schema-on-read |
| Relationships | JOINs, foreign keys | Embedded / denormalized, few or no joins |
| Transactions | Full ACID | Often limited (single document/row); some support multi-doc ACID now (MongoDB 4+) |
| Scaling | Vertical first; horizontal is hard (sharding) | Built for horizontal scaling |
| Consistency | Strong | Often eventual (tunable) |
| Query | SQL (standard, powerful) | DB-specific APIs |
| Best for | Structured data, complex queries, integrity (banking, ERP, CRM, billing) | Huge scale, flexible/fast-changing data, simple access patterns |
| Examples | MySQL, PostgreSQL, Oracle, SQL Server | MongoDB, Redis, Cassandra, DynamoDB, Neo4j |

## 2. NoSQL types

| Type | Data looks like | Examples | Use cases |
|---|---|---|---|
| **Key-Value** | `"session:42" → {...}` | Redis, DynamoDB, Memcached | Cache, sessions, rate limits, leaderboards |
| **Document** | JSON documents | MongoDB, Couchbase, Firestore | Product catalogs, CMS, user profiles |
| **Column-family / wide-column** | Row key → many columns, stored by column family | Cassandra, HBase, ScyllaDB | Time series, IoT, messaging, logs, huge writes |
| **Graph** | Nodes + edges | Neo4j, Neptune | Social networks, recommendations, fraud rings |
| **Search** | Inverted index | Elasticsearch, OpenSearch | Full-text search, log analytics |
| **Time-series** | (time, value) | InfluxDB, TimescaleDB | Metrics, monitoring |

Document example (MongoDB) – order with items embedded:
```json
{
  "_id": "ord_1001",
  "customer": { "id": 7, "name": "Arun" },
  "items": [
    { "sku": "PEN", "qty": 2, "price": 10 },
    { "sku": "BOOK", "qty": 1, "price": 50 }
  ],
  "total": 70,
  "status": "PAID"
}
```

## 3. How to choose
Choose **SQL** when:
- Data is relational and structured; integrity matters (money, inventory, bookings).
- You need complex queries, joins, reports, ad-hoc analysis.
- You need multi-row ACID transactions.

Choose **NoSQL** when:
- Massive scale / very high write throughput (Cassandra).
- Schema changes often or varies per record (Mongo).
- Simple key lookups with very low latency (Redis).
- Data is naturally a graph (Neo4j).

**Polyglot persistence** – real systems mix them:
```
Orders/payments  → PostgreSQL / MySQL
Cache/sessions   → Redis
Product search   → Elasticsearch
Activity logs    → Cassandra / ClickHouse
Recommendations  → Graph DB
```

## Questions
1. **SQL vs NoSQL?** Table above.
2. **Is NoSQL schema-less?** Schema is flexible, but the application still assumes a structure.
3. **Can NoSQL do transactions?** Many now support limited ACID (MongoDB multi-document, DynamoDB transactions).
4. **Which DB for a chat app's messages?** Cassandra/HBase (write-heavy, partition by conversation) or sharded MySQL; Redis for online status.
5. **Which DB for a banking app?** Relational (ACID).
6. **Why is horizontal scaling easier in NoSQL?** Data modelled around a partition key with no joins, so it splits naturally across nodes.
