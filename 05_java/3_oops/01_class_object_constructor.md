# 01 – Class, Object, Constructor, this, static

**OOP (Object-Oriented Programming)** puts data and the methods that use it together, inside objects.

| | Meaning | Real-life example |
|---|---|---|
| **Class** | A blueprint | House plan |
| **Object** | A real thing made from it | The actual house |

You can build many houses from one plan. Each has its own colour (**fields**), and all of them can open their doors (**methods**).

## 1. Class and object

```java
class Student {
    String name;                    // fields: each object has its own copy
    int marks;

    Student(String name, int marks) {       // constructor
        this.name = name;                   // this.name = the field, name = the parameter
        this.marks = marks;
    }

    void show() {
        System.out.println(name + " " + marks);
    }
}

public class ClassDemo {
    public static void main(String[] args) {
        Student a = new Student("Arun", 80);
        Student b = new Student("Priya", 95);
        a.show();
        b.show();
        Student c = a;          // the same object with a second name
        c.marks = 100;
        a.show();
    }
}
```

Output:

```text
Arun 80
Priya 95
Arun 100
```

```
 Stack                 Heap
 a ──────────┐
             ├──────►  Student { "Arun", 100 }
 c ──────────┘
 b ─────────────────►  Student { "Priya", 95 }
```

Local variables live on the **stack**. Objects live on the **heap**. When nothing points to an object any more, the **garbage collector** may remove it.

## 2. Constructors
- Same name as the class, and **no return type**.
- Runs automatically with `new`.
- If you write none, Java adds an empty one. If you write any constructor, Java does **not** add it.

```java
class Box {
    int length, width;

    Box() {
        this(1, 1);                 // calls the other constructor: must come first
        System.out.println("default box");
    }

    Box(int length, int width) {    // constructor overloading
        this.length = length;
        this.width = width;
    }

    Box(Box other) {                // copy constructor
        this(other.length, other.width);
    }
}

public class ConstructorDemo {
    public static void main(String[] args) {
        Box a = new Box();
        Box b = new Box(4, 5);
        Box c = new Box(b);
        c.length = 10;              // b does not change
        System.out.println(a.length + " " + b.length + " " + c.length);
    }
}
```

Output:

```text
default box
1 4 10
```

| Constructor | Method |
|---|---|
| Same name as the class | Any name |
| No return type | Must have one |
| Called by `new` | Called by name |
| Not inherited | Inherited |

## 3. static: belongs to the class, not to an object

```java
class Counter {
    static int total = 0;      // one copy shared by all objects
    int id;                    // each object has its own

    Counter() {
        total++;
        id = total;
    }
}

public class StaticDemo {
    static {
        System.out.println("static block runs first, once");
    }

    public static void main(String[] args) {
        Counter a = new Counter();
        Counter b = new Counter();
        Counter c = new Counter();
        System.out.println(a.id + " " + c.id + " total " + Counter.total);
    }
}
```

Output:

```text
static block runs first, once
1 3 total 3
```

A static method **cannot** use `this` or non-static fields directly, because there may be no object at all.

## Solved problem: bank account

```java
class Account {
    static int nextNumber = 1001;
    int number;
    String owner;
    double balance;

    Account(String owner, double balance) {
        this.number = nextNumber++;
        this.owner = owner;
        this.balance = balance;
    }

    void deposit(double amount) {
        if (amount > 0) balance += amount;
    }

    boolean withdraw(double amount) {
        if (amount <= 0 || amount > balance) return false;
        balance -= amount;
        return true;
    }
}

public class BankDemo {
    public static void main(String[] args) {
        Account a = new Account("Arun", 1000);
        Account b = new Account("Priya", 500);
        a.deposit(200);
        System.out.println(a.withdraw(5000) + " " + a.withdraw(300));
        System.out.println(a.number + " " + a.balance + " | " + b.number + " " + b.balance);
    }
}
```

Output:

```text
false true
1001 900.0 | 1002 500.0
```

There is a problem: anyone can write `a.balance = -999`. **Encapsulation**, the next file, fixes it.

## Try yourself
1. Write a `Rectangle` class with `area()` and `perimeter()`.
2. Write a `Book` class that counts how many books were created.
