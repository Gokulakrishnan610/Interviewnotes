# 09 – CS Fundamentals Rapid Fire (80 questions)

## Operating systems
1. **OS?** Software that manages hardware and gives programs services.
2. **Kernel?** Core of the OS with full hardware access.
3. **Process vs thread?** Own memory vs shared memory inside a process.
4. **Process states?** New, ready, running, waiting, terminated.
5. **PCB?** The OS's record of a process (PID, state, registers, memory info).
6. **Context switch?** Save one process's state, load another's; pure overhead.
7. **System call?** A program's request to the kernel (`read`, `fork`).
8. **fork()?** Copies the process; returns 0 in the child.
9. **Zombie process?** Finished, but parent hasn't collected its exit status.
10. **Orphan process?** Parent died; adopted by init/systemd.
11. **Preemptive scheduling?** OS can take the CPU away.
12. **Best average waiting time?** SJF / SRTF.
13. **Fairest scheduling?** Round robin.
14. **Convoy effect?** Short jobs stuck behind long ones in FCFS.
15. **Starvation fix?** Aging.
16. **Critical section?** Code touching shared data; one at a time.
17. **Mutex vs semaphore?** Lock with owner vs counter for N resources.
18. **Deadlock conditions?** Mutual exclusion, hold and wait, no preemption, circular wait.
19. **Deadlock avoidance algorithm?** Banker's algorithm.
20. **Priority inversion fix?** Priority inheritance.
21. **Paging?** Fixed-size pages mapped to frames.
22. **Page fault?** Needed page not in RAM.
23. **Virtual memory?** Disk-backed memory larger than RAM.
24. **TLB?** Cache for page-table entries.
25. **Belady's anomaly?** FIFO gets more faults with more frames.
26. **Thrashing?** More time paging than working.
27. **Internal fragmentation?** Waste inside an allocated block.
28. **External fragmentation?** Free memory split into small holes.
29. **Spooling?** Buffering jobs for a slow device.
30. **Daemon?** Background service process.

## Networks
31. **OSI layers?** Physical, data link, network, transport, session, presentation, application.
32. **TCP/IP layers?** Link, internet, transport, application.
33. **TCP vs UDP?** Reliable and ordered vs fast and connectionless.
34. **Three-way handshake?** SYN, SYN-ACK, ACK.
35. **DNS?** Name → IP lookup.
36. **DNS port and protocol?** 53, mostly UDP.
37. **A vs CNAME record?** Name → IP vs name → another name.
38. **TTL?** How long a DNS answer is cached.
39. **HTTP vs HTTPS ports?** 80 vs 443.
40. **TLS gives?** Encryption, integrity, authentication.
41. **IPv4 vs IPv6 size?** 32 bits vs 128 bits.
42. **Private IP ranges?** 10/8, 172.16/12, 192.168/16.
43. **NAT?** Many private IPs share one public IP.
44. **Subnet /24 hosts?** 254 usable.
45. **MAC address?** Hardware address on a local network.
46. **ARP?** IP → MAC on a LAN.
47. **DHCP?** Gives IP addresses automatically.
48. **Router vs switch?** Between networks by IP vs inside a network by MAC.
49. **Ping uses?** ICMP.
50. **Latency vs bandwidth?** Delay vs data per second.

## Web and APIs
51. **HTTP stateless?** Yes; each request stands alone.
52. **GET vs POST?** Read, idempotent vs create, not idempotent.
53. **PUT vs PATCH?** Replace whole vs partial update.
54. **401 vs 403?** Not authenticated vs not allowed.
55. **500 vs 503?** Server bug vs temporarily unavailable.
56. **REST?** Resources at URLs + HTTP methods, stateless.
57. **Session vs JWT?** Server-side state vs signed self-contained token.
58. **Authentication vs authorization?** Who you are vs what you may do.
59. **CORS?** Browser rule controlling cross-origin reads.
60. **WebSocket?** Persistent two-way connection.
61. **SQL injection fix?** Parameterized queries.
62. **XSS fix?** Escape output, CSP, HttpOnly cookies.
63. **CSRF fix?** CSRF tokens, SameSite cookies.
64. **CDN?** Edge servers caching content near users.
65. **Idempotency?** Repeating has the same effect as once.

## Software engineering and design
66. **SDLC phases?** Requirements, design, implementation, testing, deployment, maintenance.
67. **Agile?** Short iterations, frequent working software, embrace change.
68. **Scrum events?** Sprint, planning, daily stand-up, review, retrospective.
69. **Unit vs integration test?** Alone vs together.
70. **Regression testing?** Old features still work after changes.
71. **Merge vs rebase?** Merge commit vs linear replay.
72. **Reset vs revert?** Rewrite history vs add an undo commit.
73. **CI/CD?** Automated build, test and release pipeline.
74. **Container vs VM?** Shared kernel vs full guest OS.
75. **Vertical vs horizontal scaling?** Bigger machine vs more machines.
76. **Load balancer?** Spreads requests across servers.
77. **Cache-aside?** Read cache, on miss read DB and fill cache.
78. **Message queue why?** Async work, spikes, decoupling.
79. **Monolith vs microservices?** One deployable vs many small services.
80. **CAP theorem?** During a partition, choose consistency or availability.
