# 10c – MongoDB: CRUD, Replication, Sharding

This page has what an interview needs, not every feature.

## 1. What is MongoDB?

A **document database**. Data is stored as documents that look like JSON. Inside, they are saved as **BSON** (binary JSON), which also has types such as date and decimal.

```json
{ "_id": 1, "name": "Arun", "dept": "CSE", "marks": 80, "skills": ["Java", "SQL"] }
```

- Documents of one collection **can have different fields**.
- A field can hold a list or another document.
- `_id` is the primary key. If you don't give one, MongoDB creates an **ObjectId**.

## 2. CRUD compared with SQL

These are `mongosh` commands. The collection `students` is created by the first insert.

### Create

```javascript
db.students.insertOne({ _id: 1, name: "Arun", dept: "CSE", marks: 80, skills: ["Java", "SQL"] })
db.students.insertMany([
  { _id: 2, name: "Priya", dept: "ECE", marks: 95, skills: ["Python"], city: "Chennai" },
  { _id: 3, name: "Divya", dept: "CSE", marks: 60, skills: [] }
])
```

**The collection now** (only Priya has a city, and that is fine):

| _id | name | dept | marks | skills | city |
|---|---|---|---|---|---|
| 1 | Arun | CSE | 80 | Java, SQL | |
| 2 | Priya | ECE | 95 | Python | Chennai |
| 3 | Divya | CSE | 60 | (empty) | |

### Read

| SQL | MongoDB | Result |
|---|---|---|
| `SELECT * FROM students` | `db.students.find()` | All 3 |
| `WHERE dept='CSE' AND marks>=70` | `find({ dept: "CSE", marks: { $gte: 70 } })` | Arun |
| `WHERE dept='ECE' OR marks<70` | `find({ $or: [{ dept: "ECE" }, { marks: { $lt: 70 } }] })` | Priya, Divya |
| `SELECT name` | `find({}, { name: 1, _id: 0 })` | Only names |
| `ORDER BY marks DESC LIMIT 2` | `find().sort({ marks: -1 }).limit(2)` | Priya, Arun |
| (needs another table) | `find({ skills: "SQL" })` | Arun. It searches inside the list |

`$gt`, `$gte`, `$lt`, `$lte`, `$ne`, `$in` mean >, ≥, <, ≤, ≠, IN.

### Update

```javascript
db.students.updateOne({ _id: 1 }, { $set: { marks: 85 }, $push: { skills: "Python" } })
db.students.updateMany({ dept: "CSE" }, { $inc: { marks: 5 } })
```

<div class="io">
<div>

**Before**

| _id | name | marks | skills |
|---|---|---|---|
| 1 | Arun | 80 | Java, SQL |
| 2 | Priya | 95 | Python |
| 3 | Divya | 60 | (empty) |

</div>
<div>

**After**

| _id | name | marks | skills |
|---|---|---|---|
| 1 | Arun | **90** | Java, SQL, **Python** |
| 2 | Priya | 95 | Python |
| 3 | Divya | **65** | (empty) |

</div>
</div>

Arun: 80 → 85 by the first command → 90 by the second.

**Upsert** = update it, or insert it if it doesn't exist: `updateOne({ _id: 9 }, { $set: { name: "Ravi" } }, { upsert: true })`

### Delete

```javascript
db.students.deleteOne({ _id: 9 })
db.students.deleteMany({ marks: { $lt: 40 } })
```

`deleteMany({})` deletes **everything**, like `DELETE` without `WHERE`.

### GROUP BY and JOIN: the aggregation pipeline

Data goes through steps, one after another.

```javascript
db.students.aggregate([
  { $match: { marks: { $gte: 50 } } },                                        // WHERE
  { $group: { _id: "$dept", students: { $sum: 1 }, avg: { $avg: "$marks" } } }, // GROUP BY
  { $sort: { _id: 1 } }                                                       // ORDER BY
])
```

| _id | students | avg |
|---|---|---|
| CSE | 2 | 77.5 |
| ECE | 1 | 95 |

`$lookup` is the LEFT JOIN of MongoDB. If you need it in every query, the design is probably wrong for MongoDB.

### Index

`db.students.createIndex({ marks: 1 })`. Before it, a search on marks used **COLLSCAN** (reads every document). After it, **IXSCAN** (uses the index). See it with `.explain()`.

## 3. Replication: the replica set

A **replica set** is a group of servers with **the same data**. Usually there are 3.

```mermaid
flowchart TD
    App[Application] -->|writes| P[(Primary)]
    App -.->|reads, if you allow it| S1
    P -->|oplog| S1[(Secondary 1)]
    P -->|oplog| S2[(Secondary 2)]
    S1 <-.->|heartbeat| S2
```

| Word | Meaning |
|---|---|
| **Primary** | The only one that takes writes |
| **Secondary** | Copies the primary's **oplog** (list of changes) and repeats it |
| **Heartbeat** | A small message every 2 seconds: "are you alive?" |
| **Election** | If the primary is silent for about 10 seconds, the others **vote** for a new one |
| **Arbiter** | Votes but has no data |

### A real test: we killed the primary

| Step | Server 1 | Server 2 | Server 3 |
|---|---|---|---|
| Start | **PRIMARY** | SECONDARY | SECONDARY |
| Insert a document | 4 documents | 4 documents | 4 documents |
| Kill server 1 | ❌ down | SECONDARY | SECONDARY |
| About 10 seconds later | ❌ down | **PRIMARY** | SECONDARY |

The application waited, and then its write worked. **No person did anything.**

**Why 3 and not 2?** A new primary needs **more than half** of the votes. With 2 servers, if one dies, the other has only 1 of 2 votes, so it can't become primary. With 3, two are left: 2 of 3.

| Setting | Means |
|---|---|
| Write concern `w: 1` | "OK" when the primary has it. Fast, but it can be lost if the primary dies now |
| Write concern `w: "majority"` | "OK" when more than half have it. Safe. This is the usual default |
| Read preference `secondary` | Read from a copy. Less load on the primary, but the data may be a little **old** |

## 4. Sharding: when the data is too big

**Replication** = the same data on many servers. **Sharding** = **different** data on each server.

```mermaid
flowchart TD
    App[Application] --> R[mongos<br/>router]
    R --> S1[(Shard 1<br/>a replica set)]
    R --> S2[(Shard 2<br/>a replica set)]
    R -.->|where is it?| C[(Config servers)]
```

| Part | Job |
|---|---|
| **Shard** | Holds a part of the data. Each shard is a replica set |
| **mongos** | The router. The app talks only to it |
| **Config servers** | Know which part is on which shard |
| **Chunk** | A range of shard key values |
| **Balancer** | Moves chunks so that the shards stay equal |

### The shard key decides everything

We put 10,000 documents into a real cluster with 2 shards, in two ways:

| Shard key | Shard 1 | Shard 2 | Result |
|---|---|---|---|
| `customer_id`, **hashed** | 4,790 | 5,210 | ✅ Balanced |
| `created` (always growing), **range** | **10,000** | 0 | ❌ Hotspot |

With a growing key, every new document is "the largest", so all of them go to the same shard. The balancer can move chunks later, but new writes still hit one server.

| Query | Goes to | Speed |
|---|---|---|
| `find({ customer_id: 42 })`: has the shard key | **One** shard | Fast (targeted) |
| `find({ amount: 500 })`: no shard key | **All** shards, then merged | Slow (scatter-gather) |

**A good shard key:** many different values, spreads writes evenly, and is in most of your queries. More strategies: [Sharding](08_sharding_and_partitioning.md).

| | Hashed | Range |
|---|---|---|
| Spreads evenly | Yes | Only with a good key |
| Range queries (`date between`) | Go to all shards | Go to a few shards |

## 5. Does MongoDB have ACID?

- A change to **one document** is always atomic, even with lists inside it.
- Transactions over **many documents** work too (version 4.0 for replica sets, 4.2 for sharded clusters). They are slower, so design to need them rarely.

## Scenario
**"You store chat messages. It started small, and now there are 200 crore messages. One server is full, and it once crashed for 2 hours. What do you do in MongoDB?"**

- **The crash → replication.** A replica set with 3 servers in different buildings. If the primary dies, a new one is ready in seconds.
- **The size → sharding.** Shard key: `{ chat_id: 1, sent_at: 1 }`. All messages of a chat are near each other, so opening a chat asks **one** shard.
- **Why not `sent_at` alone?** All new messages would go to one shard (hotspot).
- **Why not hashed message id?** Spread is perfect, but opening one chat would ask every shard.
- **Design:** one document for each message, not one document for each chat with a list inside. The list would grow past 16 MB.

## Say this in the interview
> "MongoDB is a document database. It stores JSON-like documents in collections, and the documents can have different fields. For high availability it uses a replica set: one primary takes the writes and the secondaries copy its oplog. If the primary fails, the others elect a new one. For large data it uses sharding: a router called mongos sends each query to the right shard with the help of the config servers. The shard key is the most important choice, because a bad key sends all the writes to one server."

## Questions
1. **Collection vs table?** The same idea, but documents can have different fields.
2. **What is BSON?** Binary JSON with more types, such as date and decimal.
3. **`find` vs `aggregate`?** Simple search vs grouping, joining and calculating in steps.
4. **What is a replica set?** Servers with the same data: one primary and several secondaries.
5. **What is the oplog?** The list of changes that secondaries copy.
6. **How is a new primary chosen?** An election. The winner needs more than half of the votes.
7. **Replication vs sharding?** Same data for safety vs different data for size.
8. **What is mongos?** The router of a sharded cluster.
9. **Hashed vs range sharding?** Even spread vs good range queries.
10. **When not to use MongoDB?** Many joins, strict rules between tables, complex reports.
