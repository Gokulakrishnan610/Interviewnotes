# 09 – CAP Theorem, Consistency Models, Distributed Transactions

## 1. CAP theorem
In a distributed data store, when a **network Partition** happens, you must choose between
**Consistency** and **Availability**.

| Letter | Meaning |
|---|---|
| **C** – Consistency | Every read gets the latest write (or an error) |
| **A** – Availability | Every request gets a (non-error) response, maybe stale |
| **P** – Partition tolerance | System keeps working even if messages between nodes are lost |

```mermaid
flowchart TD
    P{Network partition happens} -->|refuse/err some requests<br/>to stay correct| CP[CP<br/>HBase, MongoDB default, ZooKeeper,<br/>etcd, Spanner, bank ledgers]
    P -->|answer everyone,<br/>maybe stale data| AP[AP<br/>Cassandra, DynamoDB, CouchDB,<br/>DNS, shopping carts]
```
- Partitions **will** happen in real networks → P is not optional → the real choice is **C or A during a partition**.
- A single-node RDBMS (no partition possible) is often called "CA".

Example: two replicas, link between them breaks, user writes to replica 1.
- **CP**: replica 2 refuses reads (or errors) until the link is back → correct but unavailable.
- **AP**: replica 2 answers with old value → available but inconsistent; sync later.

## 2. PACELC (better version of CAP)
**If Partition → choose A or C; Else (normal operation) → choose Latency or Consistency.**
| System | P: A/C | E: L/C |
|---|---|---|
| Cassandra, DynamoDB | PA | EL |
| MongoDB | PC | EC |
| Spanner | PC | EC |
| MySQL async replicas | PA-ish | EL (replica reads may be stale) |

## 3. ACID vs BASE
| ACID (SQL) | BASE (many NoSQL) |
|---|---|
| Atomic, Consistent, Isolated, Durable | **B**asically **A**vailable, **S**oft state, **E**ventual consistency |
| Strong consistency | Eventual consistency |
| Banking, orders, inventory | Likes, views, feeds, carts, logs |

## 4. Consistency models (strong → weak)
| Model | Guarantee | Example |
|---|---|---|
| **Linearizable / strong** | Looks like one copy; reads see the latest write | Bank balance, locks, leader election |
| **Sequential** | All see operations in the same order | |
| **Causal** | Cause before effect (reply after the question) | Comments, chat |
| **Read-your-writes** | You see your own updates | Profile edit |
| **Monotonic reads** | Never go back in time | Feed refresh |
| **Eventual** | If writes stop, all replicas converge eventually | Like counts, DNS |

## 5. Distributed transactions

### Two-Phase Commit (2PC)
```mermaid
sequenceDiagram
    participant C as Coordinator
    participant A as DB A (Orders)
    participant B as DB B (Payments)
    C->>A: PREPARE
    C->>B: PREPARE
    A-->>C: YES (locked, ready)
    B-->>C: YES
    C->>A: COMMIT
    C->>B: COMMIT
```
If anyone votes NO → coordinator sends ABORT to all.
- ✅ Atomic across databases.
- ❌ **Blocking**: if the coordinator dies after PREPARE, participants hold locks and wait. Slow (2 network round trips + locks). Not used much in microservices.
- 3PC adds a pre-commit phase to reduce blocking (rare in practice).

### Saga pattern (microservices)
A sequence of **local transactions**; if one fails, run **compensating transactions** to undo the previous ones.
```
Create Order → Reserve Stock → Charge Payment → Ship
                         ✘ payment fails
          ← Release Stock ← Cancel Order          (compensations)
```
| Style | How |
|---|---|
| Choreography | Each service listens to events and reacts (no central brain) |
| Orchestration | A saga orchestrator tells each service what to do |

Saga = eventual consistency, no global locks, but you must design compensations and idempotency.

### Related patterns
- **Outbox pattern**: write the business row + an "event" row in the **same local transaction**; a relay publishes events to Kafka → no lost/duplicated events between DB and queue.
- **Idempotency key**: retries don't double-charge (`UNIQUE(idempotency_key)`).

## Questions
1. **Explain CAP.** During a network partition you choose consistency (reject) or availability (serve stale).
2. **Why can't we have all three?** If nodes cannot talk, a node answering must either risk stale data (lose C) or refuse (lose A).
3. **Is MySQL CP or AP?** Single node: not distributed (CA). With async replicas: reads can be stale (AP-like); with Group Replication majority: CP.
4. **What is eventual consistency? Example?** Replicas converge over time – YouTube view count, Instagram likes.
5. **2PC vs Saga?** 2PC: atomic, blocking, locks across services. Saga: local transactions + compensations, eventually consistent, scales.
6. **For a payment system, which do you prefer?** Strong consistency for the ledger (CP, single DB transaction); Saga + idempotency across services.
