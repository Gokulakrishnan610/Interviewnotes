# 07 – Replication

**Replication** = keeping **copies of the same data** on multiple servers.

Why?
1. **High availability** – if the primary dies, promote a replica.
2. **Read scaling** – send reads to replicas.
3. **Disaster recovery** – replica in another region.
4. **Analytics/backups** – run heavy jobs on a replica, not on the primary.

## 1. Primary–Replica (Master–Slave)

```mermaid
flowchart LR
    App[Application] -- writes --> P[(Primary)]
    App -- reads --> R1[(Replica 1)]
    App -- reads --> R2[(Replica 2)]
    P -- binlog stream --> R1
    P -- binlog stream --> R2
```
- All **writes** go to the primary; replicas apply the changes and serve **reads**.
- MySQL: primary writes to the **binary log** → replica's I/O thread copies it into a **relay log** → SQL thread replays it.
- Binlog formats: **statement-based** (sends SQL; non-deterministic functions like `NOW()`, `RAND()` can differ), **row-based** (sends changed rows; safe, default), **mixed**.

## 2. Sync vs async vs semi-sync

| Mode | Primary waits for | Durability | Write latency |
|---|---|---|---|
| **Asynchronous** (MySQL default) | nobody | Can lose recent commits if primary crashes | Lowest |
| **Semi-synchronous** | at least 1 replica to **receive** the log | No loss if one replica has it | Medium |
| **Synchronous** | all (or quorum) replicas to **apply** | Strong | Highest; slow replica slows everything |

## 3. Replication lag – the classic problem
With async replication, replicas are **behind** by milliseconds to seconds (or minutes under load).

Problems:
| Problem | Example | Fix |
|---|---|---|
| **Read-your-own-writes** | User updates profile, page reloads from replica → shows old data | Read from primary for that user for a few seconds after a write; or route by "last write timestamp"; or wait for replica GTID |
| **Monotonic reads** | Refresh shows new comment, refresh again (other replica) → comment gone | Stick a user to one replica (session stickiness) |
| **Consistent prefix** | Answer visible before the question | Keep causally related writes in order / same partition |

Measure lag: `SHOW REPLICA STATUS` → `Seconds_Behind_Source`.
Reduce lag: faster replica hardware, parallel replication, avoid huge transactions, smaller batches.

## 4. Failover
When the primary dies:
1. Detect failure (heartbeat / health check).
2. Choose the most up-to-date replica.
3. Promote it to primary; point other replicas to it.
4. Redirect the application (VIP, DNS, proxy like ProxySQL / MySQL Router, or orchestrator).

Risks:
- **Data loss** – async commits not yet replicated.
- **Split brain** – old primary comes back and still accepts writes → two primaries. Fix: **fencing** (STONITH), quorum-based election.

Tools: MySQL **Group Replication / InnoDB Cluster**, Orchestrator, AWS RDS Multi-AZ, Patroni (PostgreSQL).

## 5. Multi-primary (Master–Master) and leaderless

| Topology | Writes | Pros | Cons |
|---|---|---|---|
| Single primary | 1 node | Simple, no conflicts | Write bottleneck, failover needed |
| **Multi-primary** | Any primary | Write availability, multi-region writes | **Write conflicts** (same row edited in two places) |
| **Leaderless** (Dynamo, Cassandra) | Any node, quorum | Very available | Eventual consistency, conflict resolution |

Conflict resolution: last-write-wins (timestamp, may lose data), app-level merge, CRDTs, avoid conflicts by routing each record's writes to one "home" primary.

**Quorum (leaderless):** N replicas, write to W, read from R. If **W + R > N** → read sees the latest write. E.g. N=3, W=2, R=2.

## 6. Replication vs Backup vs Sharding
| | Replication | Backup | Sharding |
|---|---|---|---|
| Copies | Same data on many nodes, live | Point-in-time snapshot | **Different** data on each node |
| Protects against | Server failure | **Human error** (DROP TABLE is replicated too!) | – |
| Scales | Reads | – | Writes + storage |

## Scenario
**"A news site has one database. 95% of the work is reading, and the server is at 90% CPU. If it dies, the site is down."**

- Add **two replicas**. Send reading to them, and writing to the primary.
- If the primary dies, promote a replica. The site is back in a minute, not hours.
- **New problem:** an editor publishes an article and doesn't see it (replication lag). Let the editor read from the **primary** for a few seconds after saving.
- **Still needed:** backups. If somebody deletes all articles, the replicas delete them too.

## Say this in the interview
> "Replication keeps the same data on several servers. One primary takes writes and the replicas copy its log and serve reads. It gives high availability and more read capacity, but not more write capacity. Asynchronous replication is fast, but replicas can be a little behind, so I send a user's own reads to the primary just after a write. And replication is not a backup."

In MongoDB this is called a **replica set**, with automatic elections: [MongoDB replication](10c_mongodb_basics.md).

## Questions
1. **What is replication and why?** Copies of data for availability, read scaling, DR.
2. **Master-slave vs master-master?** One writer vs many writers (conflicts).
3. **What is replication lag and how do you handle it?** Delay between primary commit and replica apply; read-your-writes routing, sticky sessions, monitor lag.
4. **Sync vs async?** Wait for replicas (safe, slow) vs don't wait (fast, possible data loss).
5. **Is replication a backup?** No – deletes and corruption replicate too; use backups + PITR. (Delayed replica helps a bit.)
6. **How do you scale reads?** Read replicas + caching.
7. **How do you scale writes?** Replication doesn't – use sharding / partitioning / better hardware / batching / queues.
8. **What is split brain?** Two nodes believe they are primary; prevent with quorum + fencing.
