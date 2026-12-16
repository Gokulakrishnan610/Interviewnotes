# 04 – Computer Networks

## 1. OSI model vs TCP/IP model

| # | OSI layer | Job | Examples | TCP/IP layer | Data unit |
|---|---|---|---|---|---|
| 7 | Application | What the user's program speaks | HTTP, DNS, SMTP, FTP, SSH | Application | Data |
| 6 | Presentation | Format, encryption, compression | TLS/SSL, JPEG, JSON encoding | Application | Data |
| 5 | Session | Open, keep, close conversations | Sessions, RPC | Application | Data |
| 4 | Transport | Process-to-process delivery, ports, reliability | **TCP, UDP** | Transport | Segment / datagram |
| 3 | Network | Routing between networks, IP addresses | **IP**, ICMP (ping), routers | Internet | Packet |
| 2 | Data link | Delivery on one local link, MAC addresses | Ethernet, Wi-Fi, switches, ARP | Link | Frame |
| 1 | Physical | Bits on the wire/air | Cables, radio, hubs | Link | Bits |

Memory trick (7 → 1): **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing.

```mermaid
flowchart LR
    subgraph Sender
        A1[HTTP data] --> A2[+ TCP header] --> A3[+ IP header] --> A4[+ Ethernet header]
    end
    A4 -->|bits| B4
    subgraph Receiver
        B4[remove Ethernet] --> B3[remove IP] --> B2[remove TCP] --> B1[HTTP data]
    end
```

Each layer adds its own header on the way down (**encapsulation**) and removes it on the way up.

**Devices:** hub (layer 1, repeats to everyone), switch (layer 2, sends to the right MAC), router (layer 3, between networks by IP), load balancer / proxy (layer 4 or 7).

## 2. TCP vs UDP

| | TCP | UDP |
|---|---|---|
| Connection | Yes (handshake) | No |
| Reliable | Yes: acknowledgements, retransmits lost data | No: fire and forget |
| Order | Guaranteed | Not guaranteed |
| Speed / overhead | Slower, 20+ byte header | Faster, 8-byte header |
| Flow and congestion control | Yes | No |
| Used for | Web (HTTP/1.1, HTTP/2), email, file transfer, SSH, databases | DNS queries, video calls, live streaming, online games, **HTTP/3 (QUIC)** |

### TCP three-way handshake and closing

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: SYN (seq = x)
    S->>C: SYN-ACK (seq = y, ack = x+1)
    C->>S: ACK (ack = y+1)
    Note over C,S: Connection open, data flows
    C->>S: FIN
    S->>C: ACK
    S->>C: FIN
    C->>S: ACK
    Note over C,S: Four-way close
```

- **Flow control:** the receiver advertises a **window** (how much it can accept) so a fast sender doesn't overwhelm it.
- **Congestion control:** slow start, then increase carefully; cut speed when packets are lost, to protect the network.

## 3. IP addresses, subnets, ports
- **IPv4:** 32 bits, written `192.168.1.10` (about 4.3 billion addresses — not enough). **IPv6:** 128 bits, `2406:da18:b3d::259`.
- **Private ranges** (not routed on the internet): `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`. **NAT** lets a whole home/office share one public IP.
- **Loopback:** `127.0.0.1` / `localhost` = this machine.
- **CIDR / subnet:** `192.168.1.0/24` → first 24 bits are the network; 2⁸ = 256 addresses, 254 usable hosts (network and broadcast addresses excluded). Subnet mask `255.255.255.0`.
- **Port:** identifies the **program** on a machine (0–65535). Well-known: 20/21 FTP, 22 SSH, 25 SMTP, 53 DNS, 80 HTTP, 443 HTTPS, 3306 MySQL, 5432 PostgreSQL, 6379 Redis, 8080 dev servers.
- **Socket** = IP + port (+ protocol). A TCP connection is identified by both ends' IP and port.
- **MAC address:** 48-bit hardware address of a network card, used inside a local network. **ARP** finds the MAC for an IP on the LAN.
- **DHCP** gives devices their IP automatically when they join a network.

## 4. DNS: the internet's phone book
Turns a name (`notes.gokulakrishnank.in`) into an IP address.

```mermaid
sequenceDiagram
    participant B as Browser / OS cache
    participant R as Resolver (ISP, 8.8.8.8, 1.1.1.1)
    participant Root as Root server
    participant TLD as .in TLD server
    participant Auth as Authoritative server (Hostinger)
    B->>R: notes.gokulakrishnank.in ?
    R->>Root: where is .in?
    Root-->>R: ask the .in servers
    R->>TLD: where is gokulakrishnank.in?
    TLD-->>R: ask ns1/ns2.dns-parking.com
    R->>Auth: notes.gokulakrishnank.in ?
    Auth-->>R: CNAME → ...vercel-dns-017.com → A 64.29.17.65
    R-->>B: 64.29.17.65 (cached for TTL seconds)
```

| Record | Meaning |
|---|---|
| **A** / **AAAA** | Name → IPv4 / IPv6 address |
| **CNAME** | Name → another name (alias). `www` → `gokulakrishnank.in` |
| **MX** | Mail server for the domain |
| **TXT** | Text: domain verification, SPF, DKIM, DMARC |
| **NS** | Which servers are authoritative for the domain |
| **CAA** | Which certificate authorities may issue HTTPS certificates |
| **ALIAS / ANAME** | CNAME-like record allowed at the root domain (provider feature) |

**TTL:** how long resolvers cache an answer. That's why a DNS change "takes time to propagate": old answers live until their TTL ends. (You saw this when moving the notes site to Vercel: a 14400-second TTL meant some resolvers kept the old Netlify answer for up to 4 hours.)

DNS uses **UDP port 53** for normal queries (small and fast) and TCP for large responses and zone transfers.

## 5. HTTPS and TLS
HTTPS = HTTP inside **TLS**. TLS gives **encryption** (no one can read it), **integrity** (no one can change it) and **authentication** (you're really talking to that site).

Simplified TLS 1.3 handshake:
1. Client says hello: supported ciphers + its key share.
2. Server replies with its key share + its **certificate** (signed by a Certificate Authority like Let's Encrypt).
3. Client checks the certificate chain against trusted CAs and that the domain name matches.
4. Both derive the same **symmetric session key** (Diffie–Hellman); all data after this is encrypted with it.

**Why both asymmetric and symmetric?** Asymmetric (public/private key) is slow but solves "how do we agree on a secret over a public network". Symmetric (AES, ChaCha20) is fast for the actual data.

## 6. "What happens when you type a URL and press Enter?" (very common)
1. **Parse** the URL: scheme (`https`), host, path. Check **HSTS** (force HTTPS).
2. **DNS lookup:** browser cache → OS cache (`/etc/hosts`) → resolver → root → TLD → authoritative server → IP address.
3. **TCP connection** to the IP on port 443 (three-way handshake). (HTTP/3 uses QUIC over UDP instead.)
4. **TLS handshake:** check the certificate, agree on keys.
5. **HTTP request:** `GET /path` with headers (Host, cookies, User-Agent).
6. On the way it may pass a **CDN** (cached copy nearby), a **load balancer**, then the **web server** (Nginx) → **application server** (Django / Spring) → **database / cache**.
7. **HTTP response:** status code, headers, HTML body.
8. **Browser renders:** parse HTML → build DOM; fetch CSS, JS, images (more requests); build CSSOM; run JavaScript; layout; paint.
9. Connection kept alive for more requests; results cached according to headers.

## 7. Interview questions
1. **TCP vs UDP?** Reliable, ordered, connection-based vs fast, connectionless, no guarantees.
2. **Why does DNS use UDP?** Queries are tiny; one request/one reply is faster without a handshake.
3. **What is a subnet mask?** Marks which part of an IP is the network and which part is the host.
4. **Public vs private IP?** Reachable on the internet vs used only inside a local network behind NAT.
5. **What is NAT?** Translating many private addresses to one public address at the router.
6. **HTTP vs HTTPS?** Plain text vs encrypted with TLS, port 80 vs 443.
7. **What is a proxy vs reverse proxy?** Forward proxy acts for **clients** (office internet filter). Reverse proxy sits in front of **servers** (Nginx, Cloudflare): load balancing, TLS, caching.
8. **What is ARP?** Finds a device's MAC address from its IP on a local network.
9. **What is ping / traceroute?** `ping` sends ICMP echo to test reachability and latency. `traceroute` shows each router hop on the path.
10. **What is bandwidth vs latency?** How much data per second vs how long one bit takes to get there.
11. **Switch vs router?** Connects devices inside one network using MACs vs connects different networks using IPs.
12. **What is a firewall?** Filters traffic by rules (IP, port, protocol, app).
