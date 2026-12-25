# 10 – SQL vs NoSQL

## 0. What are they?

**SQL (Structured Query Language)** is the language for asking questions to a **relational database**. The data is in **tables** with fixed columns, and tables are connected with keys. In daily talk, "an SQL database" means a relational one: MySQL, PostgreSQL, Oracle.

**NoSQL** means "**Not Only SQL**". It is a group of databases that don't use fixed tables. They were built for very large data, many servers, and data whose shape changes.

**Real life:** SQL is a printed form, where everybody fills in the same boxes. NoSQL is a folder, where each person puts in the papers they have.

### The same user in both

<div class="io">
<div>

**SQL: `users`**

| id | name | city |
|---|---|---|
| 1 | Arun | Chennai |
| 2 | Priya | NULL |

</div>
<div>

**SQL: `user_phones`**

| user_id | phone |
|---|---|
| 1 | 98400 |
| 1 | 98411 |
| 2 | 98422 |

</div>
</div>

**NoSQL (documents):**

```json
{ "_id": 1, "name": "Arun", "city": "Chennai", "phones": ["98400", "98411"] }
{ "_id": 2, "name": "Priya", "phones": ["98422"], "instagram": "@priya" }
```

- SQL needs a **JOIN** to show a user with phones. NoSQL reads **one document**.
- Priya has an extra field, `instagram`. In SQL you would need `ALTER TABLE` for everybody.
- But if a phone must be **unique** or connected to other data, SQL makes that easy and safe.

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

## Scenario
**"You start a company like Swiggy. Which database do you use for each part?"**

| Part | Database | Why |
|---|---|---|
| Orders, payments, wallet | **MySQL / PostgreSQL** | Money needs transactions |
| Restaurant menus | **MongoDB** | Every menu has a different shape and is read as a whole |
| Where the delivery person is now | **Redis** | Changes every few seconds, only the last value matters |
| Search "biryani near me" | **Elasticsearch** | Text search with spelling mistakes |
| All app events and logs | **Cassandra** | Huge number of writes |

**Then say:** "On day one, I would start with **only MySQL**. I would add the others when there is a real need, because every new database is more work to run."

## Say this in the interview
> "SQL databases store data in related tables with a fixed schema, and they are strong in joins and ACID transactions. NoSQL databases store documents, key-value pairs, wide columns or graphs, with a flexible schema, and they are built to scale across many servers. I choose SQL when the data is structured and correctness matters, like payments. I choose NoSQL when the shape changes often or the scale is very large and the queries are simple. Many real systems use both."

More: [Migrating to NoSQL](10b_rdbms_to_nosql_migration.md), [MongoDB](10c_mongodb_basics.md), [Web app with MongoDB](10d_mongodb_web_app.md).

## Questions
1. **SQL vs NoSQL?** Table above.
2. **Is NoSQL schema-less?** Schema is flexible, but the application still assumes a structure.
3. **Can NoSQL do transactions?** Many now support limited ACID (MongoDB multi-document, DynamoDB transactions).
4. **Which DB for a chat app's messages?** Cassandra/HBase (write-heavy, partition by conversation) or sharded MySQL; Redis for online status.
5. **Which DB for a banking app?** Relational (ACID).
6. **Why is horizontal scaling easier in NoSQL?** Data modelled around a partition key with no joins, so it splits naturally across nodes.
