# 02 – CPU Scheduling, Synchronisation and Deadlock

## 1. CPU scheduling terms

| Term | Meaning |
|---|---|
| **Arrival time (AT)** | When the process enters the ready queue |
| **Burst time (BT)** | CPU time it needs |
| **Completion time (CT)** | When it finishes |
| **Turnaround time (TAT)** | CT − AT (total time in the system) |
| **Waiting time (WT)** | TAT − BT (time spent waiting in the ready queue) |
| **Response time** | First time it gets the CPU − AT |
| **Throughput** | Processes finished per unit time |
| **Preemptive** | The OS can take the CPU away from a running process |

## 2. Algorithms

| Algorithm | Rule | Preemptive | Good | Bad |
|---|---|---|---|---|
| **FCFS** | First come, first served | No | Simple | **Convoy effect**: short jobs stuck behind a long one |
| **SJF** | Shortest burst next | No | Lowest average waiting time (optimal) | Needs burst time in advance; **starvation** of long jobs |
| **SRTF** | Shortest *remaining* time next | Yes | Even lower waiting time | Starvation, many switches |
| **Priority** | Highest priority next | Either | Important work first | Starvation → fix with **aging** (raise priority over time) |
| **Round Robin** | Each gets a **time quantum** in turn | Yes | Fair, good response time; used in time-sharing | Too small quantum = too many switches; too large = FCFS |
| **Multilevel queue** | Separate queues (system, interactive, batch), each with its own algorithm | — | Different job types | Fixed queues can starve |
| **Multilevel feedback queue** | Jobs move between queues based on behaviour | Yes | Adapts; close to real OSes | Complex to tune |

## 3. Solved example (practise this; it's asked in written tests)

| Process | AT | BT |
|---|---|---|
| P1 | 0 | 5 |
| P2 | 1 | 3 |
| P3 | 2 | 1 |
| P4 | 3 | 2 |

### FCFS
Gantt: `| P1 0–5 | P2 5–8 | P3 8–9 | P4 9–11 |`

| | CT | TAT = CT − AT | WT = TAT − BT |
|---|---|---|---|
| P1 | 5 | 5 | 0 |
| P2 | 8 | 7 | 4 |
| P3 | 9 | 7 | 6 |
| P4 | 11 | 8 | 6 |
| **Average** | | **6.75** | **4** |

### SJF (non-preemptive)
At time 0 only P1 is there, so it runs to 5. At 5, the shortest waiting is P3 (1), then P4 (2), then P2 (3).

Gantt: `| P1 0–5 | P3 5–6 | P4 6–8 | P2 8–11 |`

| | CT | TAT | WT |
|---|---|---|---|
| P1 | 5 | 5 | 0 |
| P2 | 11 | 10 | 7 |
| P3 | 6 | 4 | 3 |
| P4 | 8 | 5 | 3 |
| **Average** | | **6** | **3.25** |

### SRTF (preemptive SJF)
At 1, P2 (3) is shorter than P1's remaining 4 → P2 runs. At 2, P3 (1) is shorter than P2's remaining 2 → P3 runs. At 3, P2 and P4 both need 2 → earlier arrival (P2) wins.

Gantt: `| P1 0–1 | P2 1–2 | P3 2–3 | P2 3–5 | P4 5–7 | P1 7–11 |`

| | CT | TAT | WT |
|---|---|---|---|
| P1 | 11 | 11 | 6 |
| P2 | 5 | 4 | 1 |
| P3 | 3 | 1 | 0 |
| P4 | 7 | 4 | 2 |
| **Average** | | **5** | **2.25** |

### Round Robin (quantum = 2)
Rule used: processes that arrive during a time slice join the queue **before** the process that was just preempted.

Gantt: `| P1 0–2 | P2 2–4 | P3 4–5 | P1 5–7 | P4 7–9 | P2 9–10 | P1 10–11 |`

| | CT | TAT | WT |
|---|---|---|---|
| P1 | 11 | 11 | 6 |
| P2 | 10 | 9 | 6 |
| P3 | 5 | 3 | 2 |
| P4 | 9 | 6 | 4 |
| **Average** | | **7.25** | **4.5** |

SRTF has the lowest average waiting time; Round Robin is worse on average but **fair** (no one waits long for their first turn).

## 4. Synchronisation
**Critical section:** code that touches shared data; only one process/thread may run it at a time.

A correct solution must give:
1. **Mutual exclusion** — one at a time.
2. **Progress** — if nobody is inside, someone who wants to enter must be able to.
3. **Bounded waiting** — nobody waits forever.

### Mutex vs semaphore

| | Mutex | Semaphore |
|---|---|---|
| What | A lock: locked/unlocked | A counter with `wait()` (P, decrement) and `signal()` (V, increment) |
| Allows | 1 thread | **Binary** semaphore: 1; **counting** semaphore: up to N |
| Ownership | Only the thread that locked it can unlock it | Any thread can signal |
| Use | Protect a critical section | Limit access to N resources (10 DB connections), signalling between threads |

**Spinlock:** a lock where the waiter keeps looping ("busy waiting") instead of sleeping. Good only for very short waits on multi-core CPUs.

**Monitor:** a language-level construct with a lock + condition variables built in. Java's `synchronized` + `wait/notify` is a monitor.

### Classic problems
| Problem | Idea | Typical solution |
|---|---|---|
| **Producer–consumer** (bounded buffer) | Producer must wait when full; consumer when empty | Semaphores `empty = N`, `full = 0`, mutex; or `BlockingQueue` in Java |
| **Readers–writers** | Many readers at once, but a writer needs it alone | Reader count + locks; `ReadWriteLock` |
| **Dining philosophers** | 5 philosophers, 5 forks, each needs 2 → deadlock if all take the left fork | Take forks in order (lower number first), or allow only 4 at the table |

**Race condition:** the result depends on the order threads run in. Example: two threads doing `count++` both read 5 and both write 6.

## 5. Deadlock
A set of processes each waiting for a resource held by another in the set, forever.

### Four necessary (Coffman) conditions — all four must hold
1. **Mutual exclusion:** a resource can be held by only one.
2. **Hold and wait:** a process holds one resource while waiting for another.
3. **No preemption:** resources can't be taken away.
4. **Circular wait:** P1 waits for P2, P2 waits for P1 (or a longer circle).

```mermaid
flowchart LR
    P1((P1)) -- waits for --> R2[R2]
    R2 -- held by --> P2((P2))
    P2 -- waits for --> R1[R1]
    R1 -- held by --> P1
```

### Handling deadlock

| Strategy | How |
|---|---|
| **Prevention** | Break one condition: request all resources at once (no hold-and-wait), allow preemption, or **number resources and always request in increasing order** (no circular wait) — the most practical |
| **Avoidance** | Only grant a request if the system stays in a **safe state** — **Banker's algorithm** |
| **Detection and recovery** | Let it happen, detect cycles in a wait-for graph, then kill a process or roll back |
| **Ignore** (ostrich) | Most desktop OSes; deadlocks are rare and rebooting is acceptable |

### Banker's algorithm (short example)
Total resources: A = 10. Three processes:

| Process | Max need | Allocated | Still needs (Max − Alloc) |
|---|---|---|---|
| P0 | 7 | 2 | 5 |
| P1 | 4 | 3 | 1 |
| P2 | 9 | 2 | 7 |

Available = 10 − (2 + 3 + 2) = **3**.
- P1 needs 1 ≤ 3 → runs, releases 3 → available 6.
- P0 needs 5 ≤ 6 → runs, releases 2 → available 8.
- P2 needs 7 ≤ 8 → runs → done.

A **safe sequence** exists (P1 → P0 → P2), so the state is **safe**. If no order could finish everyone, the state is unsafe and the request would be refused.

**Deadlock vs starvation:** in deadlock no one in the group can ever proceed. In starvation the system progresses, but one process keeps getting skipped (fix: aging).

## 6. Interview questions
1. **Which scheduling is best?** No single best: SJF minimises average waiting time, RR gives the best response time and fairness. Real OSes use multilevel feedback queues (Linux uses CFS / EEVDF, based on fair share of CPU time).
2. **What is the convoy effect?** Short processes wait behind a long one in FCFS.
3. **What is aging?** Slowly raising the priority of waiting processes so they don't starve.
4. **Preemptive vs non-preemptive?** The OS can interrupt a running process vs the process runs until it blocks or ends.
5. **Binary semaphore vs mutex?** Similar, but a mutex has an owner; a semaphore can be signalled by another thread.
6. **What is a deadlock? Give the 4 conditions.** (Section 5.)
7. **Easiest way to prevent deadlock in code?** Always acquire locks in a fixed global order.
8. **What is priority inversion?** A high-priority task waits for a low-priority task holding a lock while a medium task runs. Fix: **priority inheritance** (the low task temporarily gets the high priority).
9. **What is busy waiting?** Looping and checking a condition instead of sleeping; wastes CPU.
10. **What is the dispatcher?** The part of the OS that gives the CPU to the process chosen by the scheduler (context switch, switch to user mode, jump to the right instruction).
