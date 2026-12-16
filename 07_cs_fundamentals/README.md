# CS Fundamentals for Interviews

Every technical interview, from service companies to product companies like Zoho, has a few minutes of **core CS questions**: operating systems, computer networks, DBMS, OOP and software engineering. They are short questions, but a weak answer here hurts more than a hard coding problem you couldn't finish.

```mermaid
flowchart LR
    OS[Operating systems] --> CN[Computer networks]
    CN --> WEB[Web and APIs]
    WEB --> DB[DBMS]
    DB --> SE[Software engineering<br/>Git, testing, SDLC]
    SE --> SD[System design basics]
```

| # | File | What's in it |
|---|---|---|
| 01 | [OS basics](01_os_basics.md) | Kernel, process vs thread, process states, context switch, system calls, IPC |
| 02 | [CPU scheduling, synchronisation, deadlock](02_scheduling_sync_deadlock.md) | FCFS/SJF/SRTF/RR solved, mutex vs semaphore, classic problems, Banker's algorithm |
| 03 | [Memory management](03_memory_management.md) | Paging, virtual memory, page faults, FIFO/LRU/Optimal solved, thrashing |
| 04 | [Computer networks](04_computer_networks.md) | OSI vs TCP/IP, TCP vs UDP, handshake, IP and subnets, DNS, "what happens when you type a URL" |
| 05 | [Web and APIs](05_web_and_apis.md) | HTTP methods and status codes, REST, cookies/sessions/JWT, CORS, WebSocket, caching |
| 06 | [DBMS quick revision](06_dbms_quick_revision.md) | One-page summary, links to the full database notes |
| 07 | [Software engineering and tools](07_software_engineering.md) | SDLC, Agile/Scrum, testing types, Git, CI/CD, Docker |
| 08 | [System design basics](08_system_design_basics.md) | Scaling, load balancer, caching, queues, monolith vs microservices |
| 09 | [Rapid-fire revision](09_rapid_fire.md) | 80 one-line answers |

**Tip:** connect theory to your own work. "A process vs a thread" is a fine answer; "...and that's why our Django app runs several Gunicorn worker **processes**, while Celery handles background jobs" is a memorable one.
