# 02 – Data Types (MySQL)

Every column must have a data type. It decides **what values are allowed** and **how much space** is used.

```mermaid
flowchart LR
    DT[MySQL Data Types] --> N[Numeric]
    DT --> S[String]
    DT --> D[Date & Time]
    DT --> O[Other]
    N --> N1[TINYINT SMALLINT MEDIUMINT<br/>INT BIGINT]
    N --> N2[DECIMAL / NUMERIC]
    N --> N3[FLOAT DOUBLE]
    N --> N4[BIT BOOLEAN]
    S --> S1[CHAR VARCHAR]
    S --> S2[TEXT family]
    S --> S3[BLOB family]
    S --> S4[ENUM SET]
    D --> D1[DATE TIME DATETIME<br/>TIMESTAMP YEAR]
    O --> O1[JSON]
```

## 1. Numeric types

### Integers
| Type | Bytes | Signed range | Unsigned range | Use for |
|---|---|---|---|---|
| `TINYINT` | 1 | -128 to 127 | 0 to 255 | age, flags, ratings |
| `SMALLINT` | 2 | -32,768 to 32,767 | 0 to 65,535 | small counts |
| `MEDIUMINT` | 3 | ±8.3 million | 0 to 16.7 million | |
| `INT` / `INTEGER` | 4 | ±2.1 billion | 0 to 4.29 billion | ids, quantities |
| `BIGINT` | 8 | ±9.2 × 10^18 | 0 to 1.8 × 10^19 | huge ids, phone numbers? (no! see below) |

```sql
age TINYINT UNSIGNED        -- 0..255, cannot be negative
emp_id INT AUTO_INCREMENT
views BIGINT
```

### Exact decimals – `DECIMAL(p, s)`
- `p` = **precision** = total digits, `s` = **scale** = digits after the point.
- `DECIMAL(10,2)` → up to `99999999.99` (8 before, 2 after).
- **Exact** – always use for **money**.

### Approximate decimals – `FLOAT`, `DOUBLE`
- Stored in binary → small rounding errors. `0.1 + 0.2` may become `0.30000000000000004`.
- Use for scientific values, sensor readings, coordinates – **never money**.

| | DECIMAL | FLOAT / DOUBLE |
|---|---|---|
| Accuracy | Exact | Approximate |
| Speed | Slower | Faster |
| Use for | Money, prices | Measurements, scientific |

### Boolean
- MySQL has no real boolean. `BOOLEAN` / `BOOL` = `TINYINT(1)`. `TRUE` = 1, `FALSE` = 0.
- `BIT(n)` stores n bits.

## 2. String types

### CHAR vs VARCHAR (most asked)
| | `CHAR(n)` | `VARCHAR(n)` |
|---|---|---|
| Length | **Fixed** – always uses n characters (pads with spaces) | **Variable** – uses only what is needed (+1 or 2 bytes for length) |
| Max | 255 | 65,535 (shared with row size) |
| Speed | Slightly faster for fixed data | Saves space |
| Use for | Gender `'M'`, country code `'IN'`, PIN, fixed codes | Names, emails, addresses |

```
CHAR(5)    'ab'  → stored as 'ab   '  (5 chars)
VARCHAR(5) 'ab'  → stored as 'ab'     (2 chars + length byte)
```

### TEXT and BLOB
| Type | Max size | Stores |
|---|---|---|
| `TINYTEXT` | 255 B | text |
| `TEXT` | 64 KB | text (articles, comments) |
| `MEDIUMTEXT` | 16 MB | text |
| `LONGTEXT` | 4 GB | text |
| `BLOB` family (`TINYBLOB`..`LONGBLOB`) | same sizes | **binary** (images, files) |

- TEXT cannot have a DEFAULT value and can be indexed only by a prefix.
- In practice store files in disk/S3 and only the **path** in the DB.

### ENUM and SET
```sql
status ENUM('ACTIVE', 'INACTIVE', 'BLOCKED')   -- exactly ONE value from the list
skills SET('Java', 'SQL', 'Python')            -- ZERO OR MORE values: 'Java,SQL'
```

### Phone numbers, PIN codes, Aadhaar → `VARCHAR`, not INT
They can start with `0` or `+`, you never do math on them, and they can be longer than INT.

## 3. Date and time types

| Type | Format | Range | Notes |
|---|---|---|---|
| `DATE` | `YYYY-MM-DD` | 1000-01-01 to 9999-12-31 | birthday, hire_date |
| `TIME` | `HH:MM:SS` | -838:59:59 to 838:59:59 | duration, opening time |
| `DATETIME` | `YYYY-MM-DD HH:MM:SS` | year 1000 to 9999 | stored **as is**, no timezone |
| `TIMESTAMP` | `YYYY-MM-DD HH:MM:SS` | 1970 to 2038 | stored in **UTC**, converted to session timezone |
| `YEAR` | `YYYY` | 1901 to 2155 | |

### DATETIME vs TIMESTAMP (asked often)
| | DATETIME | TIMESTAMP |
|---|---|---|
| Size | 5–8 bytes | 4–7 bytes |
| Range | 1000–9999 | 1970–2038 |
| Timezone | Not converted | Converted to/from UTC |
| Use for | Fixed dates (events, birthdays) | `created_at`, `updated_at` |

```sql
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
```

## 4. JSON
```sql
CREATE TABLE settings (user_id INT, prefs JSON);
INSERT INTO settings VALUES (1, '{"theme": "dark", "lang": "ta"}');
SELECT prefs->>'$.theme' FROM settings;      -- dark
```

## 5. Choosing the right type – example
```sql
CREATE TABLE customers (
    customer_id  INT UNSIGNED PRIMARY KEY AUTO_INCREMENT,
    full_name    VARCHAR(100) NOT NULL,
    email        VARCHAR(150) NOT NULL UNIQUE,
    phone        VARCHAR(15),
    gender       CHAR(1),
    age          TINYINT UNSIGNED,
    balance      DECIMAL(12,2) DEFAULT 0.00,
    rating       FLOAT,
    is_active    BOOLEAN DEFAULT TRUE,
    status       ENUM('NEW', 'VERIFIED', 'BLOCKED') DEFAULT 'NEW',
    bio          TEXT,
    dob          DATE,
    created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Quick questions
1. **CHAR vs VARCHAR?** Fixed vs variable length (table above).
2. **Which type for money?** `DECIMAL`, never FLOAT.
3. **Which type for phone number?** `VARCHAR`.
4. **DATETIME vs TIMESTAMP?** Timezone conversion + range (table above).
5. **What does `INT(11)` mean?** Only display width (deprecated); it does NOT limit the value. `VARCHAR(50)` does limit length.
6. **What does `UNSIGNED` do?** Removes negatives, doubles the positive range.
