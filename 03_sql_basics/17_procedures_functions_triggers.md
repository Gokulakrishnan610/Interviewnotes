# 17 – Stored Procedures, Functions, Triggers, Events

These are SQL programs **stored inside the database**.

> In the MySQL client, change the delimiter so the `;` inside the body doesn't end the statement:
> `DELIMITER $$ ... $$ DELIMITER ;`

## 1. Stored procedure

```sql
DELIMITER $$

CREATE PROCEDURE get_emps_by_dept(IN p_dept_id INT)
BEGIN
    SELECT name, salary FROM employees WHERE dept_id = p_dept_id;
END $$

DELIMITER ;

CALL get_emps_by_dept(1);
```

### Parameters: IN, OUT, INOUT
```sql
DELIMITER $$
CREATE PROCEDURE dept_stats(IN p_dept INT, OUT p_count INT, OUT p_avg DECIMAL(10,2))
BEGIN
    SELECT COUNT(*), AVG(salary) INTO p_count, p_avg
    FROM employees WHERE dept_id = p_dept;
END $$
DELIMITER ;

CALL dept_stats(1, @c, @a);
SELECT @c, @a;          -- 4, 71250.00
```

### Variables, IF, loops, error handling
```sql
DELIMITER $$
CREATE PROCEDURE give_raise(IN p_emp INT, IN p_percent DECIMAL(5,2))
BEGIN
    DECLARE v_salary DECIMAL(10,2);
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        SELECT 'Error – rolled back' AS msg;
    END;

    START TRANSACTION;
    SELECT salary INTO v_salary FROM employees WHERE emp_id = p_emp FOR UPDATE;

    IF v_salary IS NULL THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Employee not found';
    ELSEIF p_percent > 50 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Raise too high';
    ELSE
        UPDATE employees SET salary = salary * (1 + p_percent / 100) WHERE emp_id = p_emp;
    END IF;
    COMMIT;
END $$
DELIMITER ;

CALL give_raise(7, 10);
```

Loop example:
```sql
DELIMITER $$
CREATE PROCEDURE print_numbers(IN n INT)
BEGIN
    DECLARE i INT DEFAULT 1;
    DECLARE result VARCHAR(500) DEFAULT '';
    WHILE i <= n DO
        SET result = CONCAT(result, i, ' ');
        SET i = i + 1;
    END WHILE;
    SELECT result;
END $$
DELIMITER ;
```

```sql
SHOW PROCEDURE STATUS WHERE Db = 'company';
DROP PROCEDURE IF EXISTS get_emps_by_dept;
```

## 2. User-defined function
Returns **one value**, can be used **inside SELECT**.
```sql
DELIMITER $$
CREATE FUNCTION annual_salary(p_salary DECIMAL(10,2))
RETURNS DECIMAL(12,2)
DETERMINISTIC
BEGIN
    RETURN p_salary * 12;
END $$
DELIMITER ;

SELECT name, annual_salary(salary) FROM employees;
```

### Procedure vs Function
| | Procedure | Function |
|---|---|---|
| Returns | 0 or many values (OUT params, result sets) | exactly one value |
| Called by | `CALL proc()` | inside SQL: `SELECT fn(x)` |
| Use in SELECT/WHERE | No | Yes |
| Transactions (COMMIT) | Allowed | Not allowed |
| DML inside | Yes | Limited |

### Why stored procedures?
- ✅ Less network traffic (one call runs many statements), reuse, security (grant EXECUTE only), precompiled.
- ❌ Business logic hidden in DB, harder to version/test/debug, DB-vendor lock-in.

## 3. Trigger
Runs **automatically** when INSERT / UPDATE / DELETE happens on a table.

| Timing | Event | Access |
|---|---|---|
| `BEFORE` / `AFTER` | `INSERT` | `NEW.col` |
| `BEFORE` / `AFTER` | `UPDATE` | `OLD.col`, `NEW.col` |
| `BEFORE` / `AFTER` | `DELETE` | `OLD.col` |

### Audit log trigger
```sql
CREATE TABLE salary_audit (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    emp_id     INT,
    old_salary DECIMAL(10,2),
    new_salary DECIMAL(10,2),
    changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DELIMITER $$
CREATE TRIGGER trg_salary_audit
AFTER UPDATE ON employees
FOR EACH ROW
BEGIN
    IF OLD.salary <> NEW.salary THEN
        INSERT INTO salary_audit (emp_id, old_salary, new_salary)
        VALUES (OLD.emp_id, OLD.salary, NEW.salary);
    END IF;
END $$
DELIMITER ;

UPDATE employees SET salary = 47000 WHERE emp_id = 7;
SELECT * FROM salary_audit;      -- 7, 45000, 47000
```

### Validation trigger
```sql
DELIMITER $$
CREATE TRIGGER trg_check_salary
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    IF NEW.salary < 10000 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Salary too low';
    END IF;
    SET NEW.email = LOWER(NEW.email);       -- clean data before insert
END $$
DELIMITER ;
```
```sql
SHOW TRIGGERS;
DROP TRIGGER trg_check_salary;
```
Uses: audit logs, auto-fill columns, validation, keeping summary tables in sync.
Downsides: hidden logic, slows writes, hard to debug.

## 4. Event (scheduled job)
```sql
SET GLOBAL event_scheduler = ON;
CREATE EVENT cleanup_audit
ON SCHEDULE EVERY 1 DAY
DO DELETE FROM salary_audit WHERE changed_at < NOW() - INTERVAL 90 DAY;
```

## 5. Cursor (row-by-row inside a procedure)
```sql
DELIMITER $$
CREATE PROCEDURE list_names()
BEGIN
    DECLARE done INT DEFAULT 0;
    DECLARE v_name VARCHAR(50);
    DECLARE all_names TEXT DEFAULT '';
    DECLARE cur CURSOR FOR SELECT name FROM employees;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = 1;

    OPEN cur;
    read_loop: LOOP
        FETCH cur INTO v_name;
        IF done = 1 THEN LEAVE read_loop; END IF;
        SET all_names = CONCAT(all_names, v_name, ',');
    END LOOP;
    CLOSE cur;
    SELECT all_names;
END $$
DELIMITER ;
```
Cursors are slow – prefer set-based SQL whenever possible.
