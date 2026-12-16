# 12 – Backup, Recovery and Security

## Part A: Backup & recovery

### Backup types
| Type | What | Pros / cons |
|---|---|---|
| **Full** | Everything | Simple restore; slow, big |
| **Incremental** | Changes since **last backup (any type)** | Small, fast; restore needs full + every incremental |
| **Differential** | Changes since **last full** | Restore = full + latest differential; grows daily |
| **Logical** | SQL statements (`mysqldump`) | Portable, readable; slow for big DBs |
| **Physical** | Raw data files (Percona XtraBackup, snapshots) | Fast for big DBs; same version/engine needed |
| **Hot / online** | While DB is running | No downtime |
| **Cold / offline** | DB stopped | Consistent, but downtime |

```bash
mysqldump -u root -p --single-transaction company > company.sql   # consistent hot logical backup (InnoDB)
mysql -u root -p company < company.sql                             # restore
```

### Point-in-Time Recovery (PITR)
Someone ran `DELETE FROM orders` at 14:05 by mistake.
1. Restore last night's full backup (02:00).
2. Replay the **binary log** from 02:00 up to **14:04:59** (`mysqlbinlog --stop-datetime`).
3. Data is back to one second before the mistake.

### RPO and RTO
| | Meaning | Example |
|---|---|---|
| **RPO** – Recovery Point Objective | How much **data** can we lose? | "max 5 minutes of data" → backups/log shipping every 5 min |
| **RTO** – Recovery Time Objective | How long can we be **down**? | "back within 30 min" → hot standby, automated failover |

### Good practices
- 3-2-1 rule: **3** copies, **2** media types, **1** off-site.
- **Test restores regularly** – an untested backup is not a backup.
- Encrypt backups; keep them in another region/account.
- Replication ≠ backup (mistakes replicate).

## Part B: Security

### SQL injection
```java
// ❌ vulnerable
String sql = "SELECT * FROM users WHERE name = '" + name + "' AND pass = '" + pass + "'";
// input name:  ' OR '1'='1' --    → logs in without password
```
```java
// ✅ PreparedStatement – input is treated as data, never as SQL
PreparedStatement ps = con.prepareStatement("SELECT * FROM users WHERE name = ? AND pass_hash = ?");
ps.setString(1, name);
ps.setString(2, hash);
```
Other defences: input validation, least-privilege DB user (no DROP), ORM parameter binding, WAF, never show raw DB errors to users.

### Other practices
| Area | Practice |
|---|---|
| Passwords | Never store plain text → **bcrypt / Argon2** with salt (not MD5/SHA1) |
| Access | Least privilege, separate users per app, roles, no shared root |
| Encryption at rest | InnoDB tablespace encryption / disk encryption |
| Encryption in transit | TLS between app and DB |
| Sensitive columns | Encrypt or tokenize (cards, Aadhaar); mask in non-prod |
| Auditing | Audit logs of who changed what |
| Network | DB in private subnet, firewall, no public port |
| Secrets | Keep DB password in a vault/env var, not in code |
| Compliance | GDPR/DPDP – data residency, right to delete |

## Questions
1. **How do you prevent SQL injection?** Prepared statements / parameter binding + least privilege + validation.
2. **Incremental vs differential backup?** Since last backup vs since last full.
3. **What is PITR?** Restore full backup + replay logs to an exact time.
4. **RPO vs RTO?** Data loss tolerance vs downtime tolerance.
5. **How should passwords be stored?** Salted slow hash (bcrypt/Argon2).
6. **Someone dropped a production table – what do you do?** Stop writes if needed, restore latest backup to a separate server, replay binlog up to just before the DROP, copy the table back, then do a post-mortem (permissions, safeguards).
