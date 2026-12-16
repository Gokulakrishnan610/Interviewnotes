# 09 – SOLID, Singleton and a Mini Project

## 1. SOLID: five rules for good design

| Letter | Rule | Simple meaning |
|---|---|---|
| **S** | Single Responsibility | One class, one job |
| **O** | Open/Closed | Add new classes instead of editing old ones |
| **L** | Liskov Substitution | A child must work wherever its parent works |
| **I** | Interface Segregation | Many small interfaces are better than one big one |
| **D** | Dependency Inversion | Depend on interfaces, not on concrete classes |

You have used them already: **S** in the MVC project (View, Controller and DAO each have one job), and **O** and **D** in the `Shop` and `PaymentMethod` example.

## 2. Singleton: only one object of a class

```java
class Config {
    private static Config instance;

    private Config() {                       // private: nobody outside can use new
        System.out.println("created once");
    }

    public static synchronized Config getInstance() {
        if (instance == null) instance = new Config();
        return instance;
    }
}

public class SingletonDemo {
    public static void main(String[] args) {
        Config a = Config.getInstance();
        Config b = Config.getInstance();
        System.out.println(a == b);
    }
}
```

Output:

```text
created once
true
```

Uses: settings, logging, a connection pool.

## 3. Mini project: library
It uses all four pillars. Find each one while you read.

```java
import java.util.ArrayList;
import java.util.HashMap;

interface Borrowable {                              // abstraction: a contract
    int maxDays();
}

abstract class Item implements Borrowable {         // abstraction: shared base
    private final int id;                           // encapsulation
    private final String title;
    private boolean borrowed;

    Item(int id, String title) {
        this.id = id;
        this.title = title;
    }

    int getId() { return id; }
    String getTitle() { return title; }
    boolean isBorrowed() { return borrowed; }
    void setBorrowed(boolean borrowed) { this.borrowed = borrowed; }

    double fine(int daysKept) {
        int late = daysKept - maxDays();            // polymorphism: each item has its own limit
        return late > 0 ? late * 2.0 : 0;
    }
}

class Book extends Item {                           // inheritance
    Book(int id, String title) { super(id, title); }
    @Override
    public int maxDays() { return 14; }
}

class Magazine extends Item {
    Magazine(int id, String title) { super(id, title); }
    @Override
    public int maxDays() { return 7; }
}

class Library {
    private final HashMap<Integer, Item> items = new HashMap<>();

    void add(Item item) { items.put(item.getId(), item); }

    void borrow(int id) {
        Item item = items.get(id);
        if (item == null) System.out.println("No such item");
        else if (item.isBorrowed()) System.out.println(item.getTitle() + " is already taken");
        else {
            item.setBorrowed(true);
            System.out.println("Borrowed " + item.getTitle() + " for " + item.maxDays() + " days");
        }
    }

    void giveBack(int id, int daysKept) {
        Item item = items.get(id);
        if (item == null || !item.isBorrowed()) {
            System.out.println("Not borrowed");
            return;
        }
        item.setBorrowed(false);
        System.out.println("Returned " + item.getTitle() + ", fine " + item.fine(daysKept));
    }

    ArrayList<String> available() {
        ArrayList<String> list = new ArrayList<>();
        for (Item i : items.values()) if (!i.isBorrowed()) list.add(i.getTitle());
        return list;
    }
}

public class LibraryApp {
    public static void main(String[] args) {
        Library lib = new Library();
        lib.add(new Book(1, "Core Java"));
        lib.add(new Magazine(2, "Tech Weekly"));
        lib.borrow(1);
        lib.borrow(1);
        lib.borrow(2);
        System.out.println(lib.available());
        lib.giveBack(1, 10);
        lib.giveBack(2, 10);
        lib.borrow(9);
    }
}
```

Output:

```text
Borrowed Core Java for 14 days
Core Java is already taken
Borrowed Tech Weekly for 7 days
[]
Returned Core Java, fine 0.0
Returned Tech Weekly, fine 6.0
No such item
```

## Try yourself
1. Add a `Dvd` that can be kept for 3 days. Which existing classes must change? *(None. That is the Open/Closed rule.)*
2. Record which member borrowed each item.
3. Study the parking lot in `../../02_lld_parking_lot/` and name the pillar behind each class.
