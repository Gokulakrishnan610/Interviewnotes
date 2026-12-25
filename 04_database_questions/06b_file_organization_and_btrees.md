# 06b – File Organization, B-Tree and B+ Tree (step by step)

[Indexing](06_indexing_internals.md) explains how to **use** indexes. This page explains how the data sits on the disk and how the trees **grow and shrink**.

## 1. From a row to the disk

| Word | Meaning |
|---|---|
| **Record** | One row |
| **Block (page)** | The smallest piece the database reads, for example 4 KB or 16 KB |
| **File** | All the blocks of a table |
| **Blocking factor** | How many records fit in one block |

**Reading a block from the disk is the slow part.** So we count **blocks read**, not rows.

**Spanned vs unspanned:** if a record doesn't fit in the space left in a block, a spanned file continues it in the next block. An unspanned file leaves the space empty and starts a new block.

## 2. File organization: how are the rows placed?

| Type | How | Good for | Bad for |
|---|---|---|---|
| **Heap** | A new row goes wherever there is space | Fast insert, reading everything | Finding one row (read all blocks) |
| **Sequential (sorted)** | Rows are sorted by a key | Range queries, reports in order | Insert in the middle |
| **Hash** | `hash(key)` gives the block | Finding one exact value | Ranges, such as `age > 20` |
| **Clustered** | Rows of **related tables** that are read together are kept together | Joins on that key | Reading only one of the tables |
| **B+ tree** | Rows sit in the leaves of a B+ tree | Both exact and range queries | A little extra space (InnoDB uses this) |

**Real life:** heap = clothes thrown on a chair. Sequential = books in alphabetical order. Hash = a locker number from your roll number.

### Hashing: static, extendible, linear

| | Number of buckets | When full |
|---|---|---|
| **Static** | Fixed | Adds overflow chains, which get slow |
| **Extendible** | Grows, using a directory of pointers | Splits only the full bucket; the directory may double |
| **Linear** | Grows one bucket at a time | Splits buckets in a fixed order, no directory |

## 3. Types of index

| Index | Built on | Dense or sparse | How many |
|---|---|---|---|
| **Primary** | The sorted key of the file (unique) | Sparse is enough | 1 |
| **Clustering** | The sorted column of the file (not unique) | Sparse | 1 |
| **Secondary** | Any other column | Must be dense | Many |

- **Dense:** one entry for **every record**.
- **Sparse:** one entry for **every block**. It works only if the file is sorted on that key.
- **Multilevel:** an index on the index. A B+ tree is a multilevel index that keeps itself balanced.

### How much does an index save?

1,000,000 records of 100 bytes, blocks of 4096 bytes, index entry of 12 bytes:

| Step | Calculation | Result |
|---|---|---|
| Records in a block | 4096 ÷ 100 | 40 |
| Blocks in the file | 1,000,000 ÷ 40 | 25,000 |
| Index entries in a block | 4096 ÷ 12 | 341 |
| Sparse index blocks | 25,000 ÷ 341 | 74 |

| Method | Blocks read to find one row |
|---|---|
| Heap, no index | 12,500 on average, 25,000 at worst |
| Sorted file, binary search | 15 |
| Sparse index, binary search | 7 + 1 = 8 |
| Multilevel index | **3** (top block, index block, data block) |

## 4. B-tree

A **B-tree of order m** is a balanced search tree where a node has many keys.

| Rule | Order m | Order 3 |
|---|---|---|
| Most children | m | 3 |
| Most keys | m − 1 | 2 |
| Fewest children (not root or leaf) | ⌈m/2⌉ | 2 |
| Fewest keys (not root) | ⌈m/2⌉ − 1 | 1 |
| Leaves | All on the **same level** | Same |

### Insert: add to a leaf; if it is too full, split and send the middle key up

Order 3 (at most 2 keys). Insert **10, 20, 5, 6, 12, 30, 7, 17**:

```text
insert 10, 20
  [10 20]

insert 5
  [5 10 20] too full -> 10 goes up
        [10]
      /      \
   [5]        [20]

insert 6, 12
        [10]
      /      \
  [5 6]      [12 20]

insert 30
  [12 20 30] too full -> 20 goes up
        [10 20]
      /    |    \
  [5 6]  [12]   [30]

insert 7
  [5 6 7] too full -> 6 goes up
  [6 10 20] too full too -> 10 goes up: the tree grows one level
            [10]
         /        \
      [6]          [20]
     /   \        /    \
   [5]   [7]   [12]    [30]

insert 17
           [10]
        /        \
     [6]          [20]
    /   \        /    \
  [5]   [7]  [12 17]  [30]
```

A B-tree grows from the **root upwards**. That is why all leaves stay on the same level.

### Delete from a B-tree

| Case | What to do |
|---|---|
| Key in a leaf with enough keys | Remove it |
| Key in an inner node | Replace it with the next smaller (or next larger) key from a leaf, then delete that one |
| The leaf becomes too empty, and a brother has extra | **Borrow** through the parent |
| The leaf becomes too empty, and no brother has extra | **Merge** with a brother and pull a key down from the parent |

**In the last tree above:** delete 17 → just remove it. Delete 20 → replace it with 17, its next smaller key.

## 5. B+ tree

Two differences from a B-tree:

1. **All data is in the leaves.** Inner nodes hold only copies of keys, as signposts.
2. **Leaves are linked** like a list, so a range is read by walking right.

### Insert: a leaf copies the key up, an inner node moves it up

At most 3 keys in a node. Insert **10, 20, 30, 40, 50, 60, 25, 5, 70, 80**:

```text
insert 10, 20, 30
  [10 20 30]

insert 40
   [10 20 30 40] too full -> split; COPY 30 up
          [30]
        /      \
  [10 20] ->  [30 40]          30 is still in the leaf

insert 50, 60
     [30 40 50 60] too full -> split; COPY 50 up
            [30 50]
        /      |      \
  [10 20] -> [30 40] -> [50 60]

insert 25, 5
       [5 10 20 25] too full -> split; COPY 20 up
                [20 30 50]
       /        |        |        \
  [5 10] -> [20 25] -> [30 40] -> [50 60]

insert 70, 80
        [50 60 70 80] too full -> split; COPY 70 up
        [20 30 50 70] inner node too full -> split; MOVE 50 up
                     [50]
               /              \
         [20 30]                [70]
       /    |    \             /    \
  [5 10]->[20 25]->[30 40]->[50 60]->[70 80]
```

| Split of | The middle key | Why |
|---|---|---|
| **Leaf** | Is **copied** up | The data must stay in a leaf |
| **Inner node** | **Moves** up | It is only a signpost |

### Search

**Find 60:** 60 ≥ 50 → right. 60 < 70 → left child. Read `[50 60]`. Three blocks read.

**Find 20 to 60:** go down to the leaf with 20, then walk: `[20 25] → [30 40] → [50 60]`, and stop. A B-tree would have to go up and down again.

### Delete

A leaf here needs at least 2 keys.

```text
BORROW    leaves [5 10 15] [20 25], parent [20]
          delete 25 -> [20] is too small, the left brother has 3
          take 15   -> [5 10] [15 20], the parent key becomes 15

MERGE     leaves [5 10] [20 25] [30 40], parent [20 30]
          delete 25 -> [20] is too small, no brother has extra
          merge     -> [5 10 20] [30 40], the parent becomes [30]
```

## 6. B-tree vs B+ tree

| | B-tree | B+ tree |
|---|---|---|
| Data | In every node | **Only in the leaves** |
| A key appears | Once | A leaf key can also be in an inner node |
| Keys in an inner node | Fewer | **More**, so the tree is shorter |
| Leaves linked | No | **Yes** |
| One exact search | May stop early | Always goes to a leaf |
| Range search | Slow | **Fast** |
| Used by | Some file systems and databases | MySQL InnoDB, PostgreSQL, Oracle |

**Why so short?** With 16 KB pages and about 1,000 pointers in each inner page, two inner levels reach about 1,000,000 leaf pages. With 80 rows in each leaf, that is about **80 million rows in 3 page reads**.

## Scenario
**"A table of 5 crore orders. Users search by order id, and managers want all orders between two dates. Which file organization and which index?"**

- **Order id, exact search:** hash would be the fastest, but the B+ tree primary key is only 3 or 4 page reads, and the top levels are already in memory.
- **Dates, a range:** hash can't do it at all. A **B+ tree index on `order_date`** goes to the first date and walks along the linked leaves.
- **Decision:** a B+ tree for both. In MySQL: `PRIMARY KEY(order_id)` and `INDEX(order_date)`.
- **Trade-off to mention:** every insert must now update two trees, so writes are a little slower.

## Say this in the interview
> "The database reads the disk in pages, so the goal is to read few pages. A B-tree is a balanced tree with many keys in each node. In a B+ tree the data is only in the leaves and the leaves are linked. So inner nodes hold more keys, the tree is shorter, and range queries just walk along the leaves. When a node is full, it splits and the middle key goes up, so the tree always stays balanced. That's why MySQL uses B+ trees."

## Questions
1. **What is file organization?** The way records are placed in the blocks of a file: heap, sequential, hash, clustered, B+ tree.
2. **Dense vs sparse index?** One entry for every record vs one for every block. Sparse needs a sorted file.
3. **Primary vs secondary index?** On the sorted key of the file (one) vs on another column (many, always dense).
4. **Why not a binary search tree on disk?** It has one key in each node, so it is tall, and every level is a disk read.
5. **How does a B-tree stay balanced?** It splits full nodes and grows from the root.
6. **Copy up vs move up in a B+ tree?** A leaf split copies the key, an inner split moves it.
7. **Why is a range query fast in a B+ tree?** The leaves are sorted and linked.
8. **When is hash better than a B+ tree?** Only for exact matches.
9. **What happens when a node is too empty after a delete?** Borrow from a brother, or merge with it.
