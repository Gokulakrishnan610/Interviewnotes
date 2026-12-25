# 03b – Functional Dependencies, Armstrong's Axioms, Closure

This is the theory **behind** normalization. [Normalization](03_normalization.md) says "split the table". This page shows how to **prove** where to split and what the keys are.

## 1. Motivation: why do we need normal forms?

A badly designed table stores the same fact many times. That causes three problems: **insert, update and delete anomalies** ([see them in tables](03_normalization.md)).

To fix a table, we must answer one question: **which column decides which other column?** That is a functional dependency.

## 2. Functional dependency (FD)

`X → Y` means: **if two rows have the same X, they must have the same Y.** We say "X determines Y".

| roll_no | name | dept | hod |
|---|---|---|---|
| 1 | Arun | CSE | Ravi |
| 2 | Priya | ECE | Kumar |
| 3 | Arun | CSE | Ravi |

| FD | True? | Why |
|---|---|---|
| `roll_no → name` | ✅ | Each roll number has one name |
| `dept → hod` | ✅ | CSE always has Ravi |
| `name → roll_no` | ❌ | Arun has roll numbers 1 and 3 |

An FD is a **rule of the business**, not something you guess from today's rows. The rows can only prove that an FD is **false**.

| Kind | Meaning | Example |
|---|---|---|
| Trivial | Y is inside X | `{roll_no, name} → name` |
| Non-trivial | Y is not inside X | `roll_no → name` |
| Full | Needs the whole of X | `{order_id, item} → qty` |
| Partial | Only a part of the key is enough | `item → price` when the key is `{order_id, item}` |
| Transitive | Through another column | `roll_no → dept → hod` |

## 3. Armstrong's axioms

These rules let you find **new** FDs from the ones you know.

| Rule | Says | Example |
|---|---|---|
| **Reflexivity** | If Y is inside X, then `X → Y` | `{roll_no, name} → name` |
| **Augmentation** | If `X → Y`, then `XZ → YZ` | `roll_no → name` gives `{roll_no, city} → {name, city}` |
| **Transitivity** | If `X → Y` and `Y → Z`, then `X → Z` | `roll_no → dept`, `dept → hod` gives `roll_no → hod` |

Three more rules come from those:

| Rule | Says |
|---|---|
| **Union** | `X → Y` and `X → Z` give `X → YZ` |
| **Decomposition** | `X → YZ` gives `X → Y` and `X → Z` |
| **Pseudo-transitivity** | `X → Y` and `WY → Z` give `WX → Z` |

The axioms are **sound** (they never give a wrong FD) and **complete** (they can find every FD that follows).

**Careful:** you can split the **right** side, but never the left. `AB → C` does **not** mean `A → C`.

## 4. Closure

| | Written | Meaning |
|---|---|---|
| Closure of a **set of FDs** | F⁺ | **All** FDs that follow from F. It is huge, so nobody writes it out |
| Closure of **attributes** | X⁺ | All columns that X can determine. This is the one you calculate |

**How to find X⁺:** start with X. If the left side of an FD is already inside, add its right side. Repeat until nothing changes.

### Worked example

R(A, B, C, D, E) with `A → BC`, `CD → E`, `B → D`, `E → A`.

**Find A⁺:**

| Step | FD used | Closure now |
|---|---|---|
| Start | | {A} |
| 1 | `A → BC` | {A, B, C} |
| 2 | `B → D` | {A, B, C, D} |
| 3 | `CD → E` | {A, B, C, D, E} |

A⁺ has every column, so **A is a super key**. It is one column, so it is also a **candidate key**.

**Find B⁺:** {B} → {B, D}. It stops there, so B is **not** a key.

### What closure is used for

| Question | How |
|---|---|
| Is X a super key? | X⁺ contains all columns |
| Does `X → Y` follow from F? | Y is inside X⁺ |
| Are two sets of FDs equal? | Every FD of each set follows from the other |

## 5. Finding all candidate keys

1. A column that never appears on a **right** side must be in **every** key.
2. Calculate the closure of small sets first.
3. Skip any set that contains a key you already found. It is only a super key.

For the example above, every column appears on a right side, so test them all:

| Set | Closure | Candidate key? |
|---|---|---|
| A | ABCDE | ✅ |
| E | ABCDE | ✅ (`E → A`, then as before) |
| B, C, D | not all | ❌ |
| BC | ABCDE | ✅ (`B → D`, `CD → E`, `E → A`) |
| CD | ABCDE | ✅ (`CD → E`, `E → A`) |
| BD | BD | ❌ |

**Candidate keys: A, E, BC, CD.** Every column is in some key, so all are **prime** attributes.

## 6. Minimal cover (canonical cover)

The smallest set of FDs with the same meaning. Three steps:

1. Split every right side into single columns.
2. Remove extra columns from left sides.
3. Remove FDs that follow from the others.

**Example:** `A → BC`, `B → C`, `A → B`, `AB → C`

| Step | FDs |
|---|---|
| 1. Split | `A → B`, `A → C`, `B → C`, `AB → C` |
| 2. In `AB → C`, A is extra, because `B → C` already | `A → B`, `A → C`, `B → C` |
| 3. `A → C` follows from `A → B → C` | **`A → B`, `B → C`** |

## 7. A good split: lossless and dependency preserving

| Property | Meaning | Test |
|---|---|---|
| **Lossless join** (a must) | Joining the parts gives **exactly** the old table | The common column is a key of at least one part |
| **Dependency preserving** (nice to have) | Every FD can be checked inside one part, with no join | Look for each FD in the parts |

### What a bad (lossy) split looks like

<div class="io">
<div>

**Original**

| name | dept | city |
|---|---|---|
| Arun | CSE | Chennai |
| Priya | CSE | Madurai |

</div>
<div>

**Part 1**

| name | dept |
|---|---|
| Arun | CSE |
| Priya | CSE |

</div>
<div>

**Part 2**

| dept | city |
|---|---|
| CSE | Chennai |
| CSE | Madurai |

</div>
<div>

**JOIN on dept: 4 rows!**

| name | dept | city |
|---|---|---|
| Arun | CSE | Chennai |
| Arun | CSE | **Madurai** |
| Priya | CSE | **Chennai** |
| Priya | CSE | Madurai |

</div>
</div>

Two false rows appeared. The common column `dept` is not a key of either part. We have **more** rows, but we lost the truth. That is why it is called lossy.

## 8. Which normal form is a table in?

Find the candidate keys first. Then check each FD `X → Y`:

```mermaid
flowchart TD
    A[For every FD X to Y] --> B{X is a super key?}
    B -- Yes, for all --> C[BCNF]
    B -- No --> D{Y is part of some candidate key?}
    D -- Yes --> E[3NF is fine, BCNF fails]
    D -- No --> F{X is only a part of a candidate key?}
    F -- Yes --> G[Partial dependency: only 1NF]
    F -- No --> H[Transitive dependency: 2NF]
```

| Table and FDs | Key | Result |
|---|---|---|
| R(A,B,C,D): `A → B`, `B → C`, `C → D` | A | **2NF**. `B → C` is transitive |
| R(A,B,C,D,E): `AB → C`, `B → D`, `D → E` | AB | **1NF**. `B → D` is partial |
| R(student, subject, teacher): `{student, subject} → teacher`, `teacher → subject` | {student, subject}, {student, teacher} | **3NF**, not BCNF |

## Scenario
**"You get an Excel sheet with 20 columns from a hospital: patient, doctor, department, room, medicine, price. Design the tables."**

1. Ask the business for the rules: does a doctor belong to one department? Does the price depend only on the medicine? These answers are the **FDs**.
2. Write them: `patient_id → patient_name, phone`, `doctor_id → doctor_name, dept_id`, `medicine_id → price`.
3. Find the key with **closure**.
4. Make one table for each left side: `patients`, `doctors`, `medicines`, and a `visits` table that connects them.
5. Check that the join is **lossless**: every common column is a primary key on one side.

## Say this in the interview
> "A functional dependency X → Y means the same X always has the same Y. Armstrong's axioms, which are reflexivity, augmentation and transitivity, let us find all other dependencies. In practice I calculate the closure of a set of columns: if it contains every column, that set is a super key. I use this to find candidate keys, and then I split the table so that every dependency starts from a key. The split must be lossless, so the common column must be a key in one of the tables."

## Questions
1. **What is a functional dependency?** Same X means same Y.
2. **Name Armstrong's axioms.** Reflexivity, augmentation, transitivity. Derived: union, decomposition, pseudo-transitivity.
3. **What is closure?** X⁺ is every column that X determines. F⁺ is every FD that follows from F.
4. **How do you find a candidate key?** Find a minimal set whose closure has all the columns.
5. **Super key vs candidate key?** A candidate key is a super key with no extra column.
6. **What is a minimal cover?** The smallest set of FDs with the same meaning.
7. **Lossless vs dependency preserving?** No false rows after the join; every rule can be checked in one table.
8. **Is BCNF always possible?** A lossless BCNF split is always possible, but it may not preserve all dependencies. 3NF can always give both.
