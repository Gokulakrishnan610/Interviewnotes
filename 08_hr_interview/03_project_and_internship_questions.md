# 03 – Project and Internship Questions

Interviewers spend the most time on what's on your resume. For each item you must be able to answer: **what problem, who used it, your exact role, the architecture, the hardest bug, what you'd do differently.**

## 1. The project-explanation template (2 minutes)

```mermaid
flowchart LR
    P[Problem<br/>who had it] --> U[Users and scale]
    U --> R[Your role]
    R --> A[Architecture<br/>draw it]
    A --> H[Hardest challenge<br/>and how you solved it]
    H --> O[Outcome + learning]
```

Practise **drawing** each architecture on paper in under a minute: boxes for client, API, DB, cache, queue, external services.

---

## 2. REC college systems (student portal, hostel, gym, food ordering)

**What to say:** systems for Rajalakshmi Engineering College that are in production — student portal (records and academic services), hostel management (room/bed allocation, bookings, fees), gym management (memberships, attendance, slots), food ordering (menus, orders, pickup).

| Likely question | How to answer |
|---|---|
| How many users? | `[fill in: real numbers — students, daily logins, orders per day]` |
| Your stack? | `[fill in: e.g. Django/PostgreSQL backend, React frontend]` — say exactly what's used |
| How do you stop two students booking the same bed? | A DB transaction that locks the bed row (`SELECT ... FOR UPDATE`) or a unique constraint on (bed, term), so the second booking fails cleanly. Explain what **you actually** used |
| How is login and access control done? | Roles (student, warden, admin); every API checks the role **and** ownership on the server |
| How did you deploy it? | `[fill in: server/cloud, Docker, CI, domain + HTTPS]` |
| What happens on peak days (hostel allotment day)? | Indexes on the hot queries, caching read-only data, a queue for emails/notifications, `[fill in: anything you saw]` |
| Hardest bug? | `[fill in a real one: what broke, how you found it — logs/DB/reproducing — fix, prevention]` |
| How do you handle payments/fees? | `[fill in]`; key points: never trust amounts from the client, verify with the gateway's webhook, idempotency so a retry doesn't double-charge |
| What would you improve? | Automated tests, monitoring/alerts, `[fill in]` |

## 3. Exovance internship — Software Developer Intern (Apr 2025 – Nov 2025)
**What to say:** backend systems for institutional timetable optimisation and hostel operations, for campuses with 10,000+ students; turned faculty preferences, classroom constraints, reservations and occupancy rules into Django + PostgreSQL workflows; used OR-Tools.

| Likely question | How to answer |
|---|---|
| What is OR-Tools? | Google's open-source optimisation library. We describe variables (which class gets which room/slot/faculty), **hard constraints** (no faculty in two places, room capacity) and **soft constraints** with weights (staff preferences), and the CP-SAT solver finds a valid/best timetable |
| Why not write your own algorithm? | Timetabling is NP-hard; a proven constraint solver is faster and more reliable than a hand-made backtracking search |
| How long does it take to solve? | `[fill in]`; mention time limits on the solver and returning the best solution found so far |
| What if no valid timetable exists? | Report which constraints conflict (live validation), let admins relax soft constraints |
| What was your exact contribution? | `[fill in: modules you built — models, APIs, constraint encoding, validation]` |

## 4. Firstsource internship — Software Engineering Intern (Dec 2025 – Apr 2026)
**What to say:** worked on enterprise products — an exit-interview product, an AI knowledge platform and an RFP management hub — across frontend components, backend workflows, REST API integration and testing; interview-session and email-template flows, AI knowledge features, RFP management; Git-based team development. Stack: FastAPI, Django, PostgreSQL, Redis, AI agents, Docker.

**Confidentiality:** describe what **you** did and the technologies, not internal code, client names or data. It's fine to say "I can't share internal details, but the problem was..." — interviewers respect that.

| Likely question | How to answer |
|---|---|
| FastAPI vs Django — when which? | FastAPI: async, lightweight, great for APIs and real-time/AI services, automatic OpenAPI docs. Django: batteries included (ORM, admin, auth), great for full business apps |
| What is an AI agent / how did the knowledge feature work? | An LLM that can call tools/APIs in steps to finish a task. For knowledge search: documents are split into chunks, turned into embeddings, stored in a vector index; a question retrieves the closest chunks and the LLM answers from them (**RAG**). Say which parts you built |
| How did you test your code? | `[fill in: unit tests with pytest, API tests, manual QA]` |
| How did code review work? | Feature branch → pull request → review comments → fixes → merge; CI checks |
| What did you learn in a company that you didn't in college? | Working in a large existing codebase, writing code others review, estimating tasks, communicating progress |

## 5. Titanium — national tech-fest platform
**What to say:** the official platform for REC's national technical festival; one home for participants, club organisers and administrators, from registration to the final event. Next.js frontends, Django APIs, PostgreSQL, Celery + Redis for email/notifications/scheduled work, Docker on Azure Container Apps, Cloudflare CDN, role-based access.

| Likely question | Answer points |
|---|---|
| Why Celery and Redis? | Sending thousands of confirmation emails inside the request would make registration slow and fail on spikes; the request puts a job on a queue (Redis as broker) and Celery workers send them, with retries |
| How did you handle registration-day traffic? | Stateless containers that can scale out, CDN for static assets, DB indexes, background jobs; `[fill in: real peak numbers and anything that broke]` |
| Role-based access? | Each user has roles (participant, organiser, admin); every endpoint checks permissions on the server, not just by hiding buttons |
| Why Next.js + Django instead of one? | Next.js for fast, SEO-friendly pages; Django for a mature admin, ORM and auth on the backend |

## 6. AI Interview Rooms
**What to say:** company-, role- and round-specific mock interviews with spoken adaptive questions and structured feedback. React client, FastAPI WebSocket interview loop, PostgreSQL for records, Redis for live session state; Deepgram speech-to-text, Azure Speech voices, Gemini for follow-up questions and scorecards.

| Likely question | Answer points |
|---|---|
| Why WebSocket? | A conversation needs low-latency **two-way** messages (audio/transcripts in, questions out); HTTP request–response would add latency per turn |
| Why Redis for session state? | Fast, in-memory, shared between server instances, expiry for abandoned sessions; PostgreSQL keeps the durable record |
| How do you keep the LLM from going off track? | Room templates with persona, competencies and a scoring rubric in the prompt; structured (JSON) output for scorecards; validation of the output |
| Latency? | Streaming speech recognition, streaming responses, keeping the connection open |
| Honest limits | Say what's finished and what's in progress (your portfolio already does this — keep it that way) |

## 7. MeshTalk — offline BLE mesh messenger
**What to say:** an Android messenger that builds its own network over Bluetooth Low Energy; messages travel up to four hops without internet. Kotlin, Jetpack Compose, BLE advertising + GATT, flood routing, X25519 key exchange, HKDF-SHA256, ChaCha20-Poly1305 encryption, Android KeyStore identity, Room DB, media in 350-byte chunks.

| Likely question | Answer points |
|---|---|
| How does a message reach someone 3 phones away? | **Flood routing:** each phone re-broadcasts messages it hasn't seen (dedupe by message ID) with a hop limit (TTL = 4) so messages don't loop forever |
| How is it encrypted? | X25519 Diffie–Hellman gives two phones a shared secret without sending it; HKDF derives keys; ChaCha20-Poly1305 encrypts **and** authenticates each message, so relaying phones can't read or change it |
| Why chunks of 350 bytes? | BLE packets are small; photos and voice notes are split into chunks, sent, and reassembled |
| Hardest part? | `[fill in: e.g. Android BLE quirks, connection drops, battery]` |

## 8. Smart India Hackathon 2024 — National Winner
Prepare a 90-second STAR story:
- **Problem statement:** `[fill in: ministry/organisation and the problem]`
- **Your role:** `[fill in]`
- **What you built:** `[fill in: an AI system against a live government problem — what exactly it did]`
- **The final:** `[fill in: how long, what went wrong, how you recovered]`
- **Result and learning:** national winner among 50,000+ teams; learned to build for real users under a hard deadline.

## 9. DEVS REC — President
| Likely question | Answer points |
|---|---|
| What does the club do? | Student developer society at REC: `[fill in: workshops, hackathons, projects, members]` |
| What did you change as President? | `[fill in: one concrete initiative and its result]` |
| Hardest leadership moment? | `[fill in]` — use STAR |

## 10. General project questions (prepare once, use for every project)
1. **Why did you choose this tech stack?** Give a reason per piece, not "it's popular".
2. **How did you design the database?** Name 3–4 main tables and their relationships; mention indexes and constraints.
3. **How do you secure it?** HTTPS, hashed passwords, role checks on the server, parameterised queries/ORM, input validation, secrets in environment variables.
4. **How would it handle 10× users?** See [System design basics](../07_cs_fundamentals/08_system_design_basics.md).
5. **What would you do differently?** Tests from day one, monitoring, clearer API contracts — shows maturity.
6. **Show me the code / GitHub.** Make sure public repos have a clean README, no secrets (`.env`) committed, and you remember how the main parts work.
7. **Which part did you personally write?** Be precise. Interviewers check this by asking deep questions about that part.
