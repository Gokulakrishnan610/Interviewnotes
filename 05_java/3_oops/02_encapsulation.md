# 02 – Encapsulation and Access Modifiers

**Encapsulation** = keep the data private and allow changes only through methods.

**Real life:** you cannot touch the cash inside an ATM. You use its buttons, and it checks the rules.

## 1. How
1. Make the fields `private`.
2. Give `public` getters, and setters only where they are needed, with checks.

```java
class Account {
    private double balance;

    public double getBalance() {
        return balance;
    }

    public void deposit(double amount) {
        if (amount <= 0) {
            System.out.println("Invalid amount");
            return;
        }
        balance += amount;
    }
}

public class EncapsulationDemo {
    public static void main(String[] args) {
        Account a = new Account();
        a.deposit(500);
        a.deposit(-100);
        // a.balance = -999;     // compile error: balance is private
        System.out.println(a.getBalance());
    }
}
```

Output:

```text
Invalid amount
500.0
```

**Benefits:** wrong data is stopped, fields can be read-only (no setter), and you can change the inside without breaking other code.

## 2. Access modifiers

| Modifier | Same class | Same package | Subclass in another package | Everywhere |
|---|---|---|---|---|
| `private` | ✅ | ❌ | ❌ | ❌ |
| default (write nothing) | ✅ | ✅ | ❌ | ❌ |
| `protected` | ✅ | ✅ | ✅ | ❌ |
| `public` | ✅ | ✅ | ✅ | ✅ |

## 3. `final`

| Used on | Effect |
|---|---|
| Variable | Cannot be assigned again |
| Method | Cannot be overridden |
| Class | Cannot be extended (`String` is final) |

## Solved problem: make an immutable class
**Immutable** = it cannot change after it is created.

**Rules:** final class, private final fields, no setters, and copy any object that can change on its way in and out.

```java
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

final class Student {
    private final String name;
    private final List<String> skills;

    Student(String name, List<String> skills) {
        this.name = name;
        this.skills = new ArrayList<>(skills);     // copy in
    }

    public String getName() { return name; }

    public List<String> getSkills() {
        return new ArrayList<>(skills);            // copy out
    }
}

public class ImmutableDemo {
    public static void main(String[] args) {
        List<String> list = new ArrayList<>(Arrays.asList("Java"));
        Student s = new Student("Arun", list);
        list.add("SQL");                  // changes only the outside list
        s.getSkills().add("Python");      // changes only a copy
        System.out.println(s.getName() + " " + s.getSkills());
    }
}
```

Output:

```text
Arun [Java]
```

## Interview questions
1. **Encapsulation vs abstraction?** Encapsulation hides the **data** (private fields). Abstraction hides **how it works** (you see only what it does).
2. **Is a class with getters and setters for every field well encapsulated?** Only weakly. A setter without checks is almost the same as a public field.
3. **Where have you used it?** In the `Student` model of the MVC project: private fields with getters and setters.

## Try yourself
Write a `Temperature` class that refuses values below -273.15°C.
