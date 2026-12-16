# 01 – Introduction to Databases and SQL

## 1. Basic words

| Word | Meaning | Example |
|------|---------|---------|
| **Data** | Raw facts | `Arun`, `90000` |
| **Database** | Organised collection of data | `company` |
| **DBMS** | Software that manages databases | MySQL, PostgreSQL, Oracle, SQL Server, MongoDB |
| **RDBMS** | DBMS that stores data in **tables with relations** | MySQL, PostgreSQL, Oracle |
| **Table** (relation) | Data in rows and columns | `employees` |
| **Row** (record / tuple) | One entry | Arun's details |
| **Column** (field / attribute) | One property | `salary` |
| **Schema** | Structure: tables, columns, types, constraints | `CREATE TABLE ...` |
| **SQL** | Structured Query Language – the language to talk to an RDBMS | `SELECT * FROM employees;` |

```
                employees  (table)
 ┌────────┬─────────┬────────┬─────────┐
 │ emp_id │ name    │ salary │ dept_id │   <- columns
 ├────────┼─────────┼────────┼─────────┤
 │ 1      │ Arun    │ 90000  │ 1       │   <- row (record)
 │ 2      │ Priya   │ 75000  │ 1       │
 └────────┴─────────┴────────┴─────────┘
```

## 2. Why use a database instead of files?

| Problem with files | How a DBMS solves it |
|---|---|
| Duplicate data everywhere (redundancy) | Normalised tables + keys |
| Data gets inconsistent | Constraints (PK, FK, UNIQUE, CHECK) |
| Hard to search | SQL queries + indexes |
| Two people editing at once corrupts data | Transactions + locking |
| Crash loses data | Logs, backups, recovery (Durability) |
| No access control | Users, GRANT / REVOKE |

## 3. SQL command categories (must know!)

```mermaid
flowchart TD
    SQL[SQL Commands] --> DDL[DDL<br/>Data Definition]
    SQL --> DML[DML<br/>Data Manipulation]
    SQL --> DQL[DQL<br/>Data Query]
    SQL --> DCL[DCL<br/>Data Control]
    SQL --> TCL[TCL<br/>Transaction Control]
    DDL --> D1[CREATE, ALTER, DROP,<br/>TRUNCATE, RENAME]
    DML --> M1[INSERT, UPDATE, DELETE]
    DQL --> Q1[SELECT]
    DCL --> C1[GRANT, REVOKE]
    TCL --> T1[COMMIT, ROLLBACK,<br/>SAVEPOINT]
```

| Category | Works on | Commands | Auto-commit? |
|---|---|---|---|
| DDL | **Structure** of tables | CREATE, ALTER, DROP, TRUNCATE, RENAME | Yes (cannot rollback in MySQL) |
| DML | **Data** inside tables | INSERT, UPDATE, DELETE | No (can rollback inside a transaction) |
| DQL | Reading data | SELECT | – |
| DCL | Permissions | GRANT, REVOKE | Yes |
| TCL | Transactions | COMMIT, ROLLBACK, SAVEPOINT | – |

> Some books put SELECT inside DML. Both answers are accepted; say "SELECT is DQL, sometimes grouped under DML".

## 4. SQL syntax rules

- Keywords are **not case-sensitive**: `select` = `SELECT`. (Write keywords in CAPS for readability.)
- Each statement ends with `;`.
- Strings use **single quotes**: `'Arun'`. Double quotes / backticks are for identifiers in MySQL: `` `order` ``.
- Comments: `-- single line`, `# single line (MySQL)`, `/* multi line */`.
- Table/column names on Linux MySQL **are** case-sensitive for table names; column names are not.

## 5. Your first commands

```sql
SHOW DATABASES;              -- list all databases
CREATE DATABASE company;     -- create one
USE company;                 -- switch to it
SHOW TABLES;                 -- list tables
DESCRIBE employees;          -- see columns and types (short: DESC employees;)
SELECT * FROM employees;     -- see all data
DROP DATABASE company;       -- delete everything (careful!)
```

## 6. Popular databases

| Type | Examples | Use |
|---|---|---|
| Relational (SQL) | MySQL, PostgreSQL, Oracle, SQL Server, SQLite | Structured data, transactions (banking, ERP, CRM) |
| Document (NoSQL) | MongoDB, CouchDB | JSON-like flexible data |
| Key-Value | Redis, DynamoDB | Cache, sessions |
| Column-family | Cassandra, HBase | Huge write-heavy data |
| Graph | Neo4j | Relationships (social network) |

## Quick questions
1. **SQL vs MySQL?** SQL is the language; MySQL is a database software that understands SQL.
2. **DBMS vs RDBMS?** RDBMS stores data in related tables with keys and enforces constraints; a plain DBMS may store files/hierarchies without relations.
3. **What is a schema?** The blueprint – tables, columns, data types, constraints, relationships.
4. **What is a query?** A request to read or change data, written in SQL.
