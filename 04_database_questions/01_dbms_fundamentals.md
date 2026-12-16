# 01 – DBMS Fundamentals

## 1. DBMS vs RDBMS vs File system

| | File system | DBMS | RDBMS |
|---|---|---|---|
| Storage | Files | Files/hierarchy/network | **Tables** with relations |
| Relationships | None | Limited | Primary/foreign keys |
| Redundancy control | No | Some | Normalization |
| Integrity constraints | No | Some | Yes (PK, FK, CHECK…) |
| Concurrency | Poor | Yes | Yes |
| ACID | No | Partial | Yes |
| Query language | – | Varies | SQL |
| Examples | CSV, txt | XML DB, early IMS | MySQL, Oracle, PostgreSQL |

## 2. DBMS architecture

### 1-tier, 2-tier, 3-tier
```
1-tier:  User ──► DB on same machine (e.g. SQLite on your laptop)
2-tier:  Client app ──JDBC──► DB server
3-tier:  Browser ──► App server (Java/Spring) ──► DB server     ← used in real web apps
```
3-tier is preferred: security (DB not exposed), scalability (scale app servers), business logic in one place.

### Inside a DB server (what happens to a query)
```mermaid
flowchart LR
    Q[SQL query] --> P[Parser<br/>syntax check]
    P --> O[Optimizer<br/>choose best plan, indexes]
    O --> E[Execution engine]
    E --> B[Buffer pool<br/>pages in RAM]
    B <--> S[(Disk<br/>data + index files)]
    E --> L[Log manager<br/>redo / undo]
    E --> T[Transaction &<br/>lock manager]
```

## 3. Three-schema architecture & data independence

| Level | Who sees it | Describes |
|---|---|---|
| **External** (view level) | End users / apps | Only the part they need (views) |
| **Conceptual** (logical level) | DB designers | All tables, columns, relations, constraints |
| **Internal** (physical level) | DBMS | Files, pages, indexes, storage |

- **Logical data independence** – change conceptual schema (add a column) without changing external views/apps.
- **Physical data independence** – change storage (add index, move disks) without changing the conceptual schema.

## 4. Important terms

| Term | Meaning |
|---|---|
| Schema | Structure/design of DB (changes rarely) |
| Instance | Data in the DB at a given moment (changes often) |
| Degree | Number of **columns** in a relation |
| Cardinality | Number of **rows** (also used for relationship type 1:N) |
| Domain | Allowed values of an attribute |
| Tuple | A row |
| Relation | A table |
| Metadata / data dictionary | Data about data (`information_schema`) |
| DDL / DML / DCL / TCL | See SQL folder file 01 |

## 5. Keys recap
Super ⊇ Candidate ⊇ Primary. Others: alternate, composite, foreign, unique, surrogate, natural.
(Detail: `../03_sql_basics/04_constraints_and_keys.md`)

## 6. Integrity constraints
| Type | Rule |
|---|---|
| Domain integrity | Values must be of the right type/range (data type, CHECK) |
| Entity integrity | Primary key cannot be NULL |
| Referential integrity | FK must match a PK or be NULL |
| Key constraint | Keys must be unique |

## 7. Relational algebra (theory behind SQL)
| Operation | Symbol | SQL |
|---|---|---|
| Selection | σ | WHERE |
| Projection | π | SELECT columns |
| Union | ∪ | UNION |
| Set difference | − | EXCEPT |
| Cartesian product | × | CROSS JOIN |
| Join | ⋈ | JOIN |
| Rename | ρ | AS |
| Intersection | ∩ | INTERSECT |
| Division | ÷ | "who bought ALL products" |

## 8. Storage engines in MySQL
| | InnoDB (default) | MyISAM |
|---|---|---|
| Transactions | ✅ | ❌ |
| Foreign keys | ✅ | ❌ |
| Locking | Row-level | Table-level |
| Crash recovery | ✅ (redo log) | Weak |
| Use | Almost always | Legacy, read-only |

## Questions
1. **What is a DBMS?** Software to store, retrieve, and manage data safely with concurrency, integrity, and recovery.
2. **Advantages of DBMS?** Less redundancy, consistency, sharing, security, backup/recovery, concurrent access, integrity.
3. **What is data independence?** Changing one schema level without affecting the higher level.
4. **What is a data dictionary?** System tables holding metadata (tables, columns, users, indexes).
5. **Why InnoDB over MyISAM?** Transactions, FK, row locks, crash recovery.
6. **What is a relation in RDBMS?** A table – a set of tuples with the same attributes.
