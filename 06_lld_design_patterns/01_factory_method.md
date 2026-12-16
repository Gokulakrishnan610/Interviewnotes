# 01 – Factory Method Pattern

**Family:** Creational · **Practice:** [NeetCode – Factory](https://neetcode.io/problems/factory/question)

## Real-world scenarios (read this first)

> **In short:** use a Factory when the code must create **one of several related classes**, and the choice depends on input, config or the situation, but the caller should not care which.

### Where you will use it
1. **Notification service (Swiggy, Zomato, any app).** A user chooses how to be told: SMS, email, WhatsApp or push. `NotificationFactory.create(user.getPreference())` returns the right sender. The order service just calls `send()`. When the company adds WhatsApp, only the factory changes.
2. **Payment gateway selection.** An Indian user gets Razorpay, a US user gets Stripe. `PaymentGatewayFactory.forCountry(country)` hides that decision from checkout code.
3. **Reading files of different types.** An upload screen accepts `.csv`, `.xlsx` and `.json`. `ParserFactory.forFile(fileName)` returns `CsvParser`, `ExcelParser` or `JsonParser`, all with `parse()`.
4. **Database drivers.** The same app runs on MySQL in production and H2 in tests. A `ConnectionFactory` reads the config and returns the right connection. JDBC's `DriverManager.getConnection(url)` does exactly this from the URL.
5. **Games.** A level file says `"zombie"`, `"robot"`, `"dragon"`. `EnemyFactory.create(name)` turns each word into the right enemy object.
6. **Ride booking.** The user taps Bike, Auto or Cab. `RideFactory` returns a ride object with its own fare and capacity rules.

### Signs you need it
- You see the same `if (type == ...) new A() else new B()` in more than one place.
- The class to create is only known **at run time** (user input, a config file, a database value).
- New types will keep coming (a new payment gateway, a new file format).

### Don't use it when
- There is only one class and no sign of a second one. Just write `new`.

## 1. The problem
Code that creates objects with `new` and a long `if-else` is spread all over the program:

```java
Vehicle v;
if (type.equals("car"))        v = new Car();
else if (type.equals("bike"))  v = new Bike();
else if (type.equals("truck")) v = new Truck();
```

- Every place that creates a vehicle repeats this `if-else`.
- Adding `Bus` means finding and editing **every** copy.
- The caller depends on **every concrete class** (`Car`, `Bike`, `Truck`).

## 2. The idea
> **Factory Method:** define a method for creating an object, and let that method (or a subclass) decide **which class** to create. The caller only knows the **interface**.

**Real life:** you order "a pizza" at the counter. The kitchen decides how to make it. You never enter the kitchen.

There are three versions you should be able to name:

| Name | What it is |
|---|---|
| **Simple Factory** | One class with one static method that has the `if-else` or `switch`. Not an official GoF pattern, but the most asked. |
| **Factory Method** (GoF) | An abstract creator class with an abstract `create...()` method. Each **subclass** decides which product to create. |
| **Abstract Factory** | A factory that creates a **family** of related objects (for example a Windows button **and** a Windows checkbox). |

## 3. Class diagram (Factory Method)

```mermaid
classDiagram
    class Vehicle {
        <<interface>>
        +drive() String
        +wheels() int
    }
    class Car
    class Bike
    Vehicle <|.. Car
    Vehicle <|.. Bike

    class VehicleFactory {
        <<abstract>>
        +createVehicle()* Vehicle
        +deliver() String
    }
    class CarFactory {
        +createVehicle() Vehicle
    }
    class BikeFactory {
        +createVehicle() Vehicle
    }
    VehicleFactory <|-- CarFactory
    VehicleFactory <|-- BikeFactory
    CarFactory ..> Car : creates
    BikeFactory ..> Bike : creates
```

The **roles**:
- **Product** (`Vehicle`): the interface the caller uses.
- **Concrete products** (`Car`, `Bike`): the real classes.
- **Creator** (`VehicleFactory`): has the factory method `createVehicle()` and code that **uses** the product.
- **Concrete creators** (`CarFactory`, `BikeFactory`): each overrides the factory method.

## 4. Code: Simple Factory
The easiest version. All the `new` calls live in **one** place.

```java
interface Vehicle {
    String drive();
    int wheels();
}

class Car implements Vehicle {
    public String drive() { return "Driving a car"; }
    public int wheels() { return 4; }
}

class Bike implements Vehicle {
    public String drive() { return "Riding a bike"; }
    public int wheels() { return 2; }
}

class Truck implements Vehicle {
    public String drive() { return "Driving a truck"; }
    public int wheels() { return 6; }
}

class VehicleFactory {
    static Vehicle create(String type) {
        switch (type.toLowerCase()) {
            case "car":   return new Car();
            case "bike":  return new Bike();
            case "truck": return new Truck();
            default: throw new IllegalArgumentException("Unknown vehicle: " + type);
        }
    }
}

public class SimpleFactoryDemo {
    public static void main(String[] args) {
        for (String type : new String[] {"car", "bike", "truck"}) {
            Vehicle v = VehicleFactory.create(type);   // the caller never writes new Car()
            System.out.println(v.drive() + " with " + v.wheels() + " wheels");
        }
        try {
            VehicleFactory.create("plane");
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
    }
}
```

Output:

```text
Driving a car with 4 wheels
Riding a bike with 2 wheels
Driving a truck with 6 wheels
Unknown vehicle: plane
```

## 5. Code: Factory Method (the GoF version)
No `switch` at all. To add a new vehicle, you add a new **subclass** of the factory. No old code changes (Open/Closed principle).

```java
interface Vehicle {
    String drive();
}

class Car implements Vehicle {
    public String drive() { return "Driving a car"; }
}

class Bike implements Vehicle {
    public String drive() { return "Riding a bike"; }
}

abstract class VehicleFactory {
    abstract Vehicle createVehicle();             // the factory method

    String deliver() {                            // shared code that USES the product
        Vehicle v = createVehicle();
        return "Delivered: " + v.drive();
    }
}

class CarFactory extends VehicleFactory {
    Vehicle createVehicle() { return new Car(); }
}

class BikeFactory extends VehicleFactory {
    Vehicle createVehicle() { return new Bike(); }
}

public class FactoryMethodDemo {
    public static void main(String[] args) {
        VehicleFactory[] factories = { new CarFactory(), new BikeFactory() };
        for (VehicleFactory f : factories) {
            System.out.println(f.deliver());
        }
    }
}
```

Output:

```text
Delivered: Driving a car
Delivered: Riding a bike
```

## 6. Flow

```mermaid
sequenceDiagram
    participant Client
    participant CarFactory
    participant Car
    Client->>CarFactory: deliver()
    CarFactory->>CarFactory: createVehicle()
    CarFactory->>Car: new Car()
    CarFactory->>Car: drive()
    Car-->>CarFactory: "Driving a car"
    CarFactory-->>Client: "Delivered: Driving a car"
```

## 7. When to use it
- The caller should not know **which** concrete class it gets.
- The class to create is chosen at **run time** (from input, config, a file).
- You expect **new types** to be added later.

| Pros | Cons |
|---|---|
| Creation code is in one place | More classes |
| Caller depends only on the interface | Simple Factory still needs editing for a new type |
| Easy to add new types (Factory Method) | Overkill when there is only one type |

**In Java itself:** `Calendar.getInstance()`, `NumberFormat.getInstance()`, `List.of(...)`, `Integer.valueOf(...)`.

## 8. Interview questions
1. **Simple Factory vs Factory Method?** Simple Factory: one method with a `switch`. Factory Method: subclasses override a creation method, so no `switch` and no edits to add a type.
2. **Factory Method vs Abstract Factory?** Factory Method creates **one** product. Abstract Factory creates a **family** of related products that must match.
3. **Which SOLID principle does it help?** Open/Closed (add a factory, don't edit old ones) and Dependency Inversion (depend on `Vehicle`, not `Car`).
4. **Why is the constructor sometimes private in factory classes?** To force everyone to go through the factory, for example `Integer.valueOf()` can return a cached object.

## 9. Try yourself
1. Add a `Truck` to the Factory Method version. Which files did you have to change?
2. Write a `NotificationFactory` that returns an `EmailNotification`, `SmsNotification` or `PushNotification` from a string.
3. Write an Abstract Factory `UIFactory` with `createButton()` and `createCheckbox()`, and two factories: `LightUIFactory` and `DarkUIFactory`.
