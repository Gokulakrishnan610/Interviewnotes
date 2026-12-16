# 05 – Abstraction: Abstract Class and Interface

**Abstraction** = show **what** it does and hide **how**. When you drive, you use the brake pedal without knowing the parts behind it.

## 1. Abstract class
- It can have **abstract methods** (no body) and normal methods.
- You **cannot** create an object of it.
- A child must write all the abstract methods, or be abstract itself.

```java
abstract class Payment {
    double amount;

    Payment(double amount) { this.amount = amount; }     // yes, it can have a constructor

    abstract void pay();                                 // every child must write this

    void receipt() {                                     // shared by all children
        System.out.println("Receipt: " + amount);
    }
}

class UpiPayment extends Payment {
    UpiPayment(double amount) { super(amount); }

    @Override
    void pay() { System.out.println("Paid by UPI"); }
}

public class AbstractDemo {
    public static void main(String[] args) {
        Payment p = new UpiPayment(250);      // new Payment(250) would not compile
        p.pay();
        p.receipt();
    }
}
```

Output:

```text
Paid by UPI
Receipt: 250.0
```

## 2. Interface
An interface is a **contract**: whoever implements it promises to provide these methods. A class can implement **many** interfaces.

```java
interface Flyable {
    int MAX_HEIGHT = 1000;             // automatically public static final
    void fly();                        // automatically public abstract

    default void land() {              // a method with a body, since Java 8
        System.out.println("landing");
    }
}

interface Swimmable {
    void swim();
}

class Duck implements Flyable, Swimmable {
    @Override
    public void fly() { System.out.println("duck flies"); }

    @Override
    public void swim() { System.out.println("duck swims"); }
}

public class InterfaceDemo {
    public static void main(String[] args) {
        Duck d = new Duck();
        d.fly();
        d.swim();
        d.land();
        System.out.println(Flyable.MAX_HEIGHT);
    }
}
```

Output:

```text
duck flies
duck swims
landing
1000
```

## 3. The difference (asked in almost every interview)

| | Abstract class | Interface |
|---|---|---|
| Keyword | `extends` | `implements` |
| How many? | Only one | Many |
| Fields | Any kind | Only `public static final` constants |
| Constructor | Yes | No |
| Methods | Abstract and normal | Abstract, default, static, private |
| Use it when | Closely related classes **share code** | Different classes share an **ability** |
| Example | `Vehicle` → Car, Bike | `Comparable`, `Flyable` |

## Solved problem: change the payment method without changing the shop

```java
interface PaymentMethod {
    boolean pay(double amount);
}

class Cash implements PaymentMethod {
    @Override
    public boolean pay(double amount) {
        System.out.println("Cash " + amount);
        return true;
    }
}

class Card implements PaymentMethod {
    private double limit;

    Card(double limit) { this.limit = limit; }

    @Override
    public boolean pay(double amount) {
        if (amount > limit) {
            System.out.println("Card declined");
            return false;
        }
        limit -= amount;
        System.out.println("Card " + amount);
        return true;
    }
}

class Shop {
    void checkout(double total, PaymentMethod method) {     // works with ANY payment method
        System.out.println(method.pay(total) ? "Order placed" : "Order failed");
    }
}

public class ShopDemo {
    public static void main(String[] args) {
        Shop shop = new Shop();
        shop.checkout(500, new Cash());
        shop.checkout(5000, new Card(1000));
    }
}
```

Output:

```text
Cash 500.0
Order placed
Card declined
Order failed
```

`Shop` depends on the interface, not on `Cash` or `Card`. This is called **loose coupling**. You can add `Upi` tomorrow without touching `Shop`.

## Interview questions
1. **Can an abstract class have no abstract methods?** Yes. You still can't create an object of it.
2. **Can an interface extend another interface?** Yes, even several.
3. **What is a functional interface?** An interface with exactly one abstract method, such as `Runnable`. It can be written as a lambda.
4. **What is a marker interface?** An empty one, such as `Serializable`. It only marks a class.

## Try yourself
Create an interface `Playable` with `play()`, implemented by `Song` and `Video`, and play a mixed list.
