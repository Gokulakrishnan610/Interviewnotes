# 10b – Migrating from RDBMS to NoSQL

**Migration** = moving the data and the application from tables (MySQL) to documents (MongoDB). It is **not** just copying tables. The **design changes**.

## 1. First ask: should we move at all?

| Good reason | Bad reason |
|---|---|
| The data doesn't fit on one server, and writes keep growing | "NoSQL is modern" |
| Every record has different fields | One query is slow (add an **index** first) |
| The app always reads one whole object, such as a product page | You need many joins and reports |
| | The data is money, with strict rules across many tables |

You can also move **only one part**. For example, keep orders in MySQL and move the product catalogue to MongoDB.

## 2. How the words change

| MySQL | MongoDB |
|---|---|
| Database | Database |
| Table | **Collection** |
| Row | **Document** |
| Column | **Field** |
| Primary key | `_id` |
| JOIN | **Embedding**, or `$lookup` |
| Foreign key | Only a stored id. MongoDB doesn't check it |
| `ALTER TABLE` | Not needed |

## 3. Four tables become one document

In MySQL, one order needs 4 tables and 3 joins ([the 3NF tables](03_normalization.md)):

<div class="io">
<div>

**`customers`**

| customer_id | name | city |
|---|---|---|
| 1 | Arun | Chennai |
| 2 | Priya | Mumbai |

</div>
<div>

**`orders`**

| order_id | customer_id |
|---|---|
| 1 | 1 |
| 2 | 2 |
| 3 | 1 |

</div>
<div>

**`items`**

| item_id | name | price |
|---|---|---|
| 1 | Pen | 10 |
| 2 | Book | 50 |
| 3 | Bag | 800 |

</div>
<div>

**`order_items`**

| order_id | item_id | qty |
|---|---|---|
| 1 | 1 | 5 |
| 1 | 2 | 2 |
| 2 | 2 | 1 |
| 3 | 3 | 1 |

</div>
</div>

In MongoDB, order 1 is **one document**, read in one step:

```json
{
  "_id": 1,
  "customer": { "id": 1, "name": "Arun", "city": "Chennai" },
  "items": [
    { "name": "Pen",  "price": 10, "qty": 5 },
    { "name": "Book", "price": 50, "qty": 2 }
  ],
  "total": 150
}
```

**In SQL you design from the data. In MongoDB you design from the questions the app asks.**

## 4. Embed or reference?

| | **Embed** (put it inside) | **Reference** (store the id) |
|---|---|---|
| Use when | They are read together | They are read separately |
| How many | A few | Many, or it grows without a limit |
| Changes | Rarely | Often |
| Example | Items inside an order, addresses of a user | Comments of a viral post, students of a college |

One document can be at most **16 MB**. So never embed a list that grows forever.

**Note:** the customer's city is now copied into every order. If Arun moves, old orders keep the old city. For an order, that is what we want, because it is the address at that time. For a profile, use a reference.

## 5. The steps

```mermaid
flowchart LR
    A[1. List the queries<br/>of the app] --> B[2. Design the<br/>documents]
    B --> C[3. Copy the<br/>old data]
    C --> D[4. Keep new changes<br/>in sync]
    D --> E[5. Check: counts,<br/>sums, samples]
    E --> F[6. Move reads,<br/>then writes]
    F --> G[7. Keep the old DB<br/>for some time]
```

### Copying: let MySQL make the documents

```sql
SELECT JSON_OBJECT(
         '_id', o.order_id,
         'customer', JSON_OBJECT('id', c.customer_id, 'name', c.name, 'city', c.city),
         'items', JSON_ARRAYAGG(JSON_OBJECT('name', i.name, 'price', i.price, 'qty', oi.qty)),
         'total', SUM(i.price * oi.qty)
       ) AS doc
FROM orders o
JOIN customers   c  ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id   = o.order_id
JOIN items       i  ON i.item_id     = oi.item_id
GROUP BY o.order_id, c.customer_id, c.name, c.city;
```

Save the result in `orders.json`, then load it:

```bash
mongoimport --db shop --collection orders --file orders.json
```

### Checking

| Check | MySQL | MongoDB | Same? |
|---|---|---|---|
| Number of orders | 3 | 3 | ✅ |
| Total money | 1000 | 1000 | ✅ |

## 6. How to switch over

| Way | How | Downtime | Risk |
|---|---|---|---|
| **Big bang** | Stop the app, copy everything, start with the new DB | Yes | High, but simple |
| **Double write** | The app writes to **both** for some time | No | The two can become different if one write fails |
| **CDC** (change data capture) | A tool such as Debezium reads the MySQL binary log and sends each change | No | More tools to run |
| **Step by step** | Move one feature at a time | No | Slow, but safest |

## 7. Problems you will meet

| Problem | What to do |
|---|---|
| No foreign keys | Check in the app |
| Transactions across documents are slower | Design so that one action changes **one document**, which is always atomic |
| Copied data becomes old | Decide which copies must be updated, and which are history |
| Types change (DECIMAL, DATE) | Use `Decimal128` and `Date`, not text |
| Reports with many joins | Keep them in SQL, or copy the data to a warehouse |

## Scenario
**"Our e-commerce product table has 300 columns, because a phone has RAM and a shirt has a size. Most cells are NULL. Would you move to MongoDB?"**

- **Yes, for the products.** Each product is one document with only its own fields: `{name: "Phone", ram: "8 GB"}` and `{name: "Shirt", size: "M"}`.
- **No, for orders and payments.** They have a fixed shape and need transactions across tables. Keep them in MySQL.
- **How:** move product **reading** first, with CDC keeping MongoDB up to date. Compare for two weeks. Then move writing. Keep the MySQL table for a month in case we must go back.
- **Another option to mention:** a `JSON` column in MySQL may be enough, without a new database.

## Say this in the interview
> "Before migrating, I check whether we really need it, because an index or a cache may solve the problem. If we do, I don't copy tables one by one. I list the queries of the application and design documents for them: data that is read together is embedded, and big or independent data is referenced. Then I copy the old data, keep new changes in sync with double writes or change data capture, compare counts and totals, move the reads first and the writes later, and keep the old database until I'm sure."

## Questions
1. **Can you copy each table to a collection?** You can, but then you need joins in a database that is weak at joins.
2. **Embed vs reference?** Read together and small → embed. Large, growing or shared → reference.
3. **How do you migrate without downtime?** Copy the old data, sync the changes (CDC or double write), check, switch reads, then writes.
4. **What do you lose?** Foreign keys, easy joins, and simple transactions across many rows.
5. **How do you know the migration is correct?** Compare counts, sums and random samples, and run both for some time.
