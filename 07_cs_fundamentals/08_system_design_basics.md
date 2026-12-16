# 08 – System Design Basics

Freshers aren't asked to design YouTube, but they **are** asked "how would you scale this?" and "why Redis?", especially when their resume has real projects. This page gives you the vocabulary.

## 1. Scaling

| | Vertical scaling (scale up) | Horizontal scaling (scale out) |
|---|---|---|
| How | Bigger machine (more CPU/RAM) | More machines behind a load balancer |
| Limit | Hardware maximum; single point of failure | Nearly unlimited |
| Complexity | Simple | Needs stateless app servers, shared sessions, distributed data |

**Stateless servers** are the key to horizontal scaling: keep sessions in Redis or use tokens, keep files in object storage (S3/Azure Blob), so any server can handle any request.

## 2. The building blocks

```mermaid
flowchart LR
    U[Users] --> DNS[DNS] --> CDN[CDN<br/>static files]
    U --> LB[Load balancer]
    LB --> S1[App server]
    LB --> S2[App server]
    S1 --> Cache[(Redis cache)]
    S1 --> DBP[(Primary DB<br/>writes)]
    DBP --> DBR[(Read replica<br/>reads)]
    S1 --> MQ[[Message queue]]
    MQ --> W[Workers<br/>email, PDF, AI jobs]
    S1 --> OS[(Object storage<br/>images, videos)]
```

| Block | Why it exists | Examples |
|---|---|---|
| **Load balancer** | Spread traffic, remove dead servers (health checks) | Nginx, HAProxy, AWS ALB, Azure Front Door |
| **Cache** | Serve hot data from memory, protect the DB | Redis, Memcached |
| **CDN** | Static content close to users | Cloudflare, CloudFront |
| **Read replicas** | Scale reads; primary handles writes | PostgreSQL streaming replication |
| **Sharding** | Split data across DBs when one can't hold it | By user ID, by region |
| **Message queue** | Do slow work later; absorb spikes; decouple services | RabbitMQ, Kafka, Redis + Celery, SQS |
| **Object storage** | Cheap, durable file storage | S3, Azure Blob |

**Load-balancing algorithms:** round robin, least connections, IP hash (same user → same server), weighted.

## 3. Caching strategies

| Strategy | How | Trade-off |
|---|---|---|
| **Cache-aside** (most common) | App reads cache; on miss reads DB and stores in cache with a TTL | Can serve stale data until TTL or invalidation |
| Write-through | Write to cache and DB together | Slower writes, always fresh |
| Write-back | Write to cache, DB later | Fast, risk of loss |

**Eviction:** LRU, LFU, TTL. **Problems:** stale data, **cache stampede** (many requests miss at once → lock or early refresh), memory limits.

## 4. Synchronous vs asynchronous work
If something is slow and the user doesn't need it **right now** (sending emails, generating reports, AI processing, resizing images), put it on a **queue** and return immediately. A worker picks it up. This keeps APIs fast and lets you retry failures.

## 5. Monolith vs microservices

| | Monolith | Microservices |
|---|---|---|
| Deploy | One unit | Each service separately |
| Start | Fast and simple — **right for most new products** | Heavy setup |
| Scaling | Whole app together | Each service as needed |
| Failure | One bug can take everything down | Isolated (if designed well) |
| Data | One database | Database per service |
| Cost | Low | Network calls, monitoring, distributed transactions |

A good answer: "Start with a **modular monolith**; split out a service only when a part needs independent scaling or a separate team."

## 6. Reliability words
- **Availability:** % of time the system works. 99.9% ≈ 8.7 hours down per year; 99.99% ≈ 52 minutes.
- **Redundancy:** no single point of failure (two app servers, DB replica, backups).
- **Rate limiting:** protect the system from abuse (token bucket).
- **Circuit breaker:** stop calling a failing service for a while, return a fallback.
- **Idempotency:** retries don't duplicate effects.
- **Observability:** logs, metrics, traces, alerts.
- **Consistency:** strong (everyone sees the latest write) vs eventual (replicas catch up soon).

## 7. How to answer "design X" at fresher level
1. **Requirements:** functional (what it does) and non-functional (users, reads vs writes, latency).
2. **Core entities and APIs:** `POST /bookings`, `GET /rooms?date=`.
3. **Data model:** tables and relations; which queries need indexes.
4. **High-level diagram:** client → LB → app → DB, + cache/queue if needed.
5. **Deep dive one problem:** double booking → transaction + unique constraint or row lock.
6. **Scale and trade-offs:** what breaks first at 10× users and how you'd fix it.

**Use your own projects as examples** — a hostel booking system already has the classic problem (two students booking the last bed), a fest platform has traffic spikes on registration day, and an AI interview app has real-time WebSocket sessions with state in Redis.

## 8. Interview questions
1. **How would you handle 10× traffic tomorrow?** Cache hot reads, add app servers behind the LB, add DB read replicas, move slow work to queues, CDN for static files, then find the next bottleneck with metrics.
2. **Why Redis?** In-memory, very fast; used for caching, sessions, rate limiting, queues (Celery broker), pub/sub, live state.
3. **What is a single point of failure?** One component whose failure stops everything; remove it with redundancy.
4. **SQL or NoSQL for an e-commerce order system?** SQL: orders and payments need transactions and consistency. NoSQL could serve the product catalogue or activity logs.
5. **What is eventual consistency?** Replicas may briefly differ but will agree soon if no new writes happen.
6. **Kafka vs RabbitMQ?** Kafka: a durable log, very high throughput, consumers can replay (event streaming). RabbitMQ: a classic message broker with flexible routing, messages removed after acknowledgement.
7. **How do you prevent double booking?** DB transaction with row lock (`SELECT ... FOR UPDATE`) or a unique constraint on (room, bed, date); optimistic locking with a version column for low contention.
8. **What is a reverse proxy?** A server in front of app servers handling TLS, load balancing, compression and caching (Nginx).
