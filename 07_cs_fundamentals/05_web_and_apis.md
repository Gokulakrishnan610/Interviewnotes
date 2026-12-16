# 05 – Web and APIs

## 1. Client–server model

```mermaid
flowchart LR
    B[Browser / mobile app] -->|HTTP request| LB[Load balancer / Nginx]
    LB --> A1[App server 1]
    LB --> A2[App server 2]
    A1 --> C[(Redis cache)]
    A1 --> D[(PostgreSQL)]
    A2 --> C
    A2 --> D
    A1 --> Q[[Queue]] --> W[Background worker<br/>emails, reports]
```

This is the shape of most real apps, including Django + Celery + Redis stacks.

## 2. HTTP basics
HTTP is a **stateless** request–response protocol: each request carries everything the server needs; the server doesn't remember the previous one by itself.

### Methods

| Method | Use | Safe (no change) | Idempotent (repeat = same result) |
|---|---|---|---|
| GET | Read | Yes | Yes |
| POST | Create / trigger an action | No | **No** (two POSTs = two orders) |
| PUT | Replace the whole resource | No | Yes |
| PATCH | Change part of it | No | Not guaranteed |
| DELETE | Remove | No | Yes |
| HEAD / OPTIONS | Headers only / what's allowed (CORS preflight) | Yes | Yes |

### Status codes

| Range | Meaning | Must-know codes |
|---|---|---|
| 1xx | Informational | 101 Switching Protocols (WebSocket upgrade) |
| 2xx | Success | 200 OK, 201 Created, 204 No Content |
| 3xx | Redirect | 301 Moved Permanently, 302 Found, 304 Not Modified (use cache) |
| 4xx | **Client** error | 400 Bad Request, 401 Unauthorized (not logged in), 403 Forbidden (logged in, not allowed), 404 Not Found, 405 Method Not Allowed, 409 Conflict, 422 Unprocessable, 429 Too Many Requests |
| 5xx | **Server** error | 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable, 504 Gateway Timeout |

**401 vs 403** is asked a lot: 401 = "who are you?", 403 = "I know who you are, and no."

### HTTP versions
- **HTTP/1.1:** keep-alive connections, but one request at a time per connection.
- **HTTP/2:** many requests at once over **one** connection (multiplexing), header compression.
- **HTTP/3:** HTTP/2 ideas over **QUIC (UDP)**, faster on bad networks, no TCP head-of-line blocking.

## 3. REST
An architectural style for APIs where everything is a **resource** with a URL, and HTTP methods are the verbs.

```text
GET    /students          list
GET    /students/42       one
POST   /students          create
PUT    /students/42       replace
PATCH  /students/42       update some fields
DELETE /students/42       delete
GET    /students/42/marks nested resource
GET    /students?dept=CSE&page=2&size=20   filter + pagination
```

REST principles: client–server, **stateless**, cacheable, uniform interface, layered system.

Good API habits: nouns not verbs in URLs (`/orders`, not `/getOrders`), plural names, proper status codes, pagination, versioning (`/api/v1/`), consistent error body (`{"error": "...", "code": "..."}`), and **idempotency keys** for payments.

**REST vs GraphQL vs gRPC:** REST: simple, cacheable, many endpoints. GraphQL: one endpoint, client asks exactly the fields it needs (no over/under-fetching). gRPC: binary (Protobuf) over HTTP/2, very fast, used between internal services.

## 4. Authentication and sessions

| | Session + cookie | JWT (token) |
|---|---|---|
| Where state lives | Server stores the session (DB/Redis); browser keeps only a session ID cookie | The token itself carries the user info, **signed** by the server |
| Logout / revoke | Easy: delete the session | Hard until it expires (use short expiry + refresh tokens, or a deny-list) |
| Scaling | Needs a shared session store | Any server can verify the signature |
| Typical use | Classic web apps (Django sessions) | APIs, mobile apps, microservices |

- **Authentication** = who you are (login). **Authorization** = what you're allowed to do (roles, permissions).
- **JWT structure:** `header.payload.signature` (Base64URL). The payload is **readable** by anyone — it's signed, not encrypted. Never put passwords in it.
- **OAuth 2.0:** lets an app act on your behalf without your password ("Sign in with Google" uses OAuth 2.0 + OpenID Connect).
- **Passwords:** never stored in plain text — store a slow **salted hash** (bcrypt, Argon2, PBKDF2).
- **Cookie flags:** `HttpOnly` (JS can't read it — stops XSS stealing it), `Secure` (HTTPS only), `SameSite` (limits CSRF).

## 5. Common web security issues

| Attack | What it is | Defence |
|---|---|---|
| **SQL injection** | User input changes your SQL (`' OR 1=1 --`) | Parameterized queries / ORM (`PreparedStatement`) |
| **XSS** | Attacker's script runs in other users' browsers | Escape output, Content-Security-Policy, HttpOnly cookies |
| **CSRF** | Another site makes the user's browser send a request with their cookies | CSRF tokens, SameSite cookies |
| **Brute force** | Guessing passwords | Rate limiting, lockouts, 2FA |
| **Broken access control** | User changes `/orders/5` to `/orders/6` and sees someone else's | Check ownership on the server for every request |

## 6. CORS
Browsers block JavaScript on `site-a.com` from reading responses from `api-b.com` unless the API allows it with headers like `Access-Control-Allow-Origin: https://site-a.com`. For non-simple requests the browser first sends an `OPTIONS` **preflight**. CORS is enforced by **browsers**, not servers — Postman or curl ignore it.

## 7. Real-time: polling vs WebSocket vs SSE

| | How | Use |
|---|---|---|
| Short polling | Ask every few seconds | Simple, wasteful |
| Long polling | Server holds the request until there's news | Older chat apps |
| **WebSocket** | One long-lived **two-way** connection (starts as HTTP, upgrades with 101) | Chat, live interview rooms, multiplayer, live dashboards |
| **SSE** (Server-Sent Events) | One-way stream server → browser over HTTP | Notifications, live scores, AI token streaming |

## 8. Caching on the web
- **Browser cache:** `Cache-Control: max-age=3600`, `ETag` + `If-None-Match` → `304 Not Modified`.
- **CDN** (Cloudflare, CloudFront): copies static files to servers near users.
- **Application cache:** Redis/Memcached in front of the DB. Patterns: **cache-aside** (read cache → on miss read DB and fill cache), write-through, TTL-based expiry. Hard part: **invalidation** when data changes.
- **Service worker cache:** what makes your notes website work offline.

## 9. Interview questions
1. **Is HTTP stateful?** No. State is added with cookies, sessions or tokens.
2. **PUT vs PATCH?** Replace the whole resource vs change some fields.
3. **POST vs PUT?** POST creates (server picks the ID, not idempotent); PUT replaces at a known URL (idempotent).
4. **What is idempotency and why does it matter for payments?** Repeating the request has the same effect as doing it once; with retries on bad networks, you don't want to charge twice — use an idempotency key.
5. **Cookie vs localStorage vs sessionStorage?** Cookies are sent with every request (≈4 KB, can be HttpOnly). localStorage stays until cleared (≈5 MB, JS-readable). sessionStorage clears when the tab closes.
6. **What is a CDN?** A network of edge servers that serve cached content close to the user.
7. **What is rate limiting?** Limiting requests per user/IP per time window (token bucket, sliding window); returns 429.
8. **What is an API gateway?** A single entry point in front of many services: routing, auth, rate limits, logging.
9. **Why is JWT not encrypted?** It's only signed (integrity); use HTTPS for privacy and keep secrets out of the payload.
10. **What is a webhook?** The server calls **your** URL when an event happens (payment succeeded), instead of you polling.
