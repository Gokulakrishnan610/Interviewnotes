# 13 – Schema Design Problems (with answers)

Interview format: *"Design the database for X."*
Steps: **entities → attributes → relationships (1:N / M:N) → keys → constraints → indexes → sample queries.**

---

## 1. Library management
Requirements: books (many copies), members, borrowing with due date and fine.

```mermaid
erDiagram
    AUTHOR }o--o{ BOOK : writes
    BOOK ||--o{ BOOK_COPY : has
    MEMBER ||--o{ LOAN : borrows
    BOOK_COPY ||--o{ LOAN : "lent in"
```
```sql
CREATE TABLE author  (author_id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(100) NOT NULL);
CREATE TABLE book    (book_id INT PRIMARY KEY AUTO_INCREMENT, isbn VARCHAR(13) UNIQUE, title VARCHAR(200) NOT NULL, published_year YEAR);
CREATE TABLE book_author (book_id INT, author_id INT, PRIMARY KEY (book_id, author_id),
    FOREIGN KEY (book_id) REFERENCES book(book_id), FOREIGN KEY (author_id) REFERENCES author(author_id));
CREATE TABLE book_copy (copy_id INT PRIMARY KEY AUTO_INCREMENT, book_id INT NOT NULL,
    status ENUM('AVAILABLE','BORROWED','LOST') DEFAULT 'AVAILABLE',
    FOREIGN KEY (book_id) REFERENCES book(book_id));
CREATE TABLE member (member_id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(100), email VARCHAR(100) UNIQUE, joined_on DATE);
CREATE TABLE loan (
    loan_id INT PRIMARY KEY AUTO_INCREMENT,
    copy_id INT NOT NULL, member_id INT NOT NULL,
    borrowed_on DATE NOT NULL, due_on DATE NOT NULL, returned_on DATE,
    fine DECIMAL(8,2) DEFAULT 0,
    FOREIGN KEY (copy_id) REFERENCES book_copy(copy_id),
    FOREIGN KEY (member_id) REFERENCES member(member_id),
    INDEX (member_id), INDEX (due_on)
);
```
Queries:
```sql
-- overdue loans
SELECT m.name, b.title, l.due_on FROM loan l
JOIN member m ON l.member_id = m.member_id
JOIN book_copy c ON l.copy_id = c.copy_id JOIN book b ON c.book_id = b.book_id
WHERE l.returned_on IS NULL AND l.due_on < CURDATE();

-- available copies of a title
SELECT COUNT(*) FROM book_copy c JOIN book b ON c.book_id = b.book_id
WHERE b.title = 'DBMS Concepts' AND c.status = 'AVAILABLE';
```
Key point: separate **book** (title info) from **book_copy** (physical item).

---

## 2. E-commerce (orders)
```mermaid
erDiagram
    CUSTOMER ||--o{ ADDRESS : has
    CUSTOMER ||--o{ ORDERS : places
    ORDERS ||--|{ ORDER_ITEM : contains
    PRODUCT ||--o{ ORDER_ITEM : "sold as"
    CATEGORY ||--o{ PRODUCT : groups
    ORDERS ||--o| PAYMENT : "paid by"
```
```sql
CREATE TABLE customer (customer_id BIGINT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(100), email VARCHAR(150) UNIQUE NOT NULL, phone VARCHAR(15));
CREATE TABLE address  (address_id BIGINT PRIMARY KEY AUTO_INCREMENT, customer_id BIGINT NOT NULL, line1 VARCHAR(200), city VARCHAR(50), pincode CHAR(6),
                       FOREIGN KEY (customer_id) REFERENCES customer(customer_id));
CREATE TABLE category (category_id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(50), parent_id INT NULL,   -- tree of categories
                       FOREIGN KEY (parent_id) REFERENCES category(category_id));
CREATE TABLE product  (product_id BIGINT PRIMARY KEY AUTO_INCREMENT, category_id INT, name VARCHAR(200), price DECIMAL(10,2) NOT NULL,
                       stock INT NOT NULL DEFAULT 0 CHECK (stock >= 0), FOREIGN KEY (category_id) REFERENCES category(category_id));
CREATE TABLE orders   (order_id BIGINT PRIMARY KEY AUTO_INCREMENT, customer_id BIGINT NOT NULL, address_id BIGINT NOT NULL,
                       status ENUM('PLACED','PAID','SHIPPED','DELIVERED','CANCELLED') DEFAULT 'PLACED',
                       total DECIMAL(12,2), created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                       FOREIGN KEY (customer_id) REFERENCES customer(customer_id), INDEX (customer_id, created_at));
CREATE TABLE order_item (order_id BIGINT, product_id BIGINT, qty INT NOT NULL CHECK (qty > 0),
                       unit_price DECIMAL(10,2) NOT NULL,                -- price SNAPSHOT at time of order
                       PRIMARY KEY (order_id, product_id),
                       FOREIGN KEY (order_id) REFERENCES orders(order_id), FOREIGN KEY (product_id) REFERENCES product(product_id));
CREATE TABLE payment  (payment_id BIGINT PRIMARY KEY AUTO_INCREMENT, order_id BIGINT UNIQUE, amount DECIMAL(12,2), method VARCHAR(20),
                       status VARCHAR(20), idempotency_key VARCHAR(64) UNIQUE, paid_at TIMESTAMP);
```
Talking points:
- `unit_price` copied into order_item – product price may change later (intentional denormalization).
- `total` stored on orders for fast listing.
- Stock decrement: `UPDATE product SET stock = stock - ? WHERE product_id = ? AND stock >= ?` inside the order transaction.
- Idempotency key prevents double payment on retry.

---

## 3. Chat / messaging app (like Cliq / WhatsApp)
```sql
CREATE TABLE users (user_id BIGINT PRIMARY KEY, name VARCHAR(100), last_seen TIMESTAMP);
CREATE TABLE conversation (conv_id BIGINT PRIMARY KEY, type ENUM('DIRECT','GROUP'), title VARCHAR(100), created_at TIMESTAMP);
CREATE TABLE conversation_member (conv_id BIGINT, user_id BIGINT, role ENUM('ADMIN','MEMBER'), joined_at TIMESTAMP,
    last_read_msg_id BIGINT,                         -- for unread count
    PRIMARY KEY (conv_id, user_id), INDEX (user_id));
CREATE TABLE message (msg_id BIGINT PRIMARY KEY,     -- Snowflake id (time-ordered)
    conv_id BIGINT NOT NULL, sender_id BIGINT NOT NULL, body TEXT, sent_at TIMESTAMP,
    INDEX (conv_id, msg_id));                        -- fetch latest messages of a chat
```
```sql
-- latest 50 messages of a chat (keyset pagination)
SELECT * FROM message WHERE conv_id = ? AND msg_id < ? ORDER BY msg_id DESC LIMIT 50;
-- unread count
SELECT COUNT(*) FROM message m JOIN conversation_member cm ON cm.conv_id = m.conv_id
WHERE cm.user_id = ? AND m.conv_id = ? AND m.msg_id > cm.last_read_msg_id;
```
Scale: shard `message` by `conv_id`; Redis for online presence; Cassandra is a common choice at huge scale.

---

## 4. Hotel / movie ticket booking (no double booking)
```sql
CREATE TABLE room (room_id INT PRIMARY KEY, hotel_id INT, room_type VARCHAR(20), price DECIMAL(10,2));
CREATE TABLE booking (booking_id BIGINT PRIMARY KEY AUTO_INCREMENT, room_id INT, customer_id BIGINT,
    check_in DATE, check_out DATE, status ENUM('HELD','CONFIRMED','CANCELLED'), created_at TIMESTAMP);
-- one row per room per night makes clashes impossible with a UNIQUE key:
CREATE TABLE room_night (room_id INT, night DATE, booking_id BIGINT,
    PRIMARY KEY (room_id, night));
```
- Booking 3 nights = insert 3 `room_night` rows in one transaction → if any night is taken, the PK fails → rollback.
- Movie seats: `UNIQUE(show_id, seat_no)` in `show_seat_booking`. Temporary hold with `status='HELD'` + `hold_expires_at`.

Overlap check (if not using per-night rows):
```sql
SELECT 1 FROM booking WHERE room_id = ? AND status <> 'CANCELLED'
  AND check_in < :new_check_out AND check_out > :new_check_in FOR UPDATE;
```

---

## 5. Social media – followers, posts, likes
```sql
CREATE TABLE users  (user_id BIGINT PRIMARY KEY, username VARCHAR(30) UNIQUE);
CREATE TABLE follow (follower_id BIGINT, followee_id BIGINT, created_at TIMESTAMP,
                     PRIMARY KEY (follower_id, followee_id), INDEX (followee_id));   -- self M:N
CREATE TABLE post   (post_id BIGINT PRIMARY KEY, user_id BIGINT, content TEXT, like_count INT DEFAULT 0, created_at TIMESTAMP,
                     INDEX (user_id, created_at));
CREATE TABLE post_like (post_id BIGINT, user_id BIGINT, PRIMARY KEY (post_id, user_id));  -- one like per user
```
```sql
-- feed: posts from people I follow
SELECT p.* FROM post p JOIN follow f ON p.user_id = f.followee_id
WHERE f.follower_id = ? ORDER BY p.created_at DESC LIMIT 20;
-- mutual followers
SELECT a.followee_id FROM follow a JOIN follow b
  ON a.followee_id = b.follower_id AND a.follower_id = b.followee_id
WHERE a.follower_id = ?;
```
`like_count` is denormalized; at scale use Redis counters and fan-out feed caches.

---

## 6. Multi-tenant SaaS (like Zoho CRM)
Three options:
| Option | How | Pros | Cons |
|---|---|---|---|
| Shared table + `tenant_id` | every table has `org_id` | Cheapest, easy to manage | Must filter `org_id` everywhere (row-level security), noisy neighbours |
| Schema per tenant | one schema/DB per org on shared servers | Good isolation, per-tenant backup | Many schemas to migrate |
| DB server per tenant | dedicated | Strongest isolation | Expensive |

Common answer: shared tables with `org_id` as the **first column of every index and the shard key**; big customers can be moved to dedicated shards.

Custom fields per tenant: JSON column, or EAV table `(entity_id, field_id, value)` – mention EAV's query cost.

---

## 7. Employee hierarchy / org chart
- **Adjacency list**: `manager_id` FK to self (simple; recursive CTE for the tree).
- **Closure table**: `(ancestor_id, descendant_id, depth)` – fast "all reports under X" without recursion.
- **Materialized path**: `path = '/1/2/4/'` → `WHERE path LIKE '/1/%'`.

## 8. Audit / history of changes
```sql
CREATE TABLE employee_history (
    hist_id BIGINT PRIMARY KEY AUTO_INCREMENT, emp_id INT, field VARCHAR(50),
    old_value VARCHAR(255), new_value VARCHAR(255), changed_by INT, changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```
Filled by trigger or application. Alternative: **SCD Type 2** – keep versions with `valid_from`, `valid_to`, `is_current`.

## 9. Soft delete
`deleted_at TIMESTAMP NULL` instead of deleting rows. Every query adds `WHERE deleted_at IS NULL`; unique constraints must consider deleted rows (e.g. `UNIQUE(email, deleted_at)` or partial index).

## 10. URL shortener
```sql
CREATE TABLE short_url (code VARCHAR(10) PRIMARY KEY, long_url TEXT NOT NULL, user_id BIGINT,
                        created_at TIMESTAMP, expires_at TIMESTAMP, clicks BIGINT DEFAULT 0);
```
Code = base62 of a unique id. Read-heavy → cache code → URL in Redis. Click counts → async increments.
