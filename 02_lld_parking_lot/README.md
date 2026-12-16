# LLD: Design a Parking Lot (basic level)

A classic, small Low-Level Design question. Plain Java, in-memory (no database), easy OOP.

## 1. The question (as the interviewer says it)

> Design a parking lot. It has spots for **bikes, cars and trucks**.
> A vehicle can park only in a spot of its own type. On entry the driver gets a **ticket**.
> On exit, the spot is freed and a **fee** is charged per hour
> (Bike Rs.10, Car Rs.20, Truck Rs.50; part of an hour = full hour).

## 2. How to answer an LLD question (the steps to follow aloud)

1. **Clarify requirements** – ask, then write them down (below).
2. **Find the nouns → classes**: Vehicle, Car, Bike, Truck, ParkingSpot, Ticket, ParkingLot.
3. **Find the verbs → methods**: park, unpark, findFreeSpot, calculateFee.
4. **Draw the class diagram** (relationships: is-a, has-a).
5. **Write the code** for the core flow.
6. **Talk about extensions** (multiple floors, payment, etc.).

### Requirements we agree on
- Fixed number of spots per type, given when the lot is created.
- Park: find the **first free** spot of the matching type, give a ticket. If none → reject.
- Unpark: given ticket id → free the spot → return fee.
- Show status of all spots.
- Out of scope (say this!): multiple floors, payment methods, reservations, concurrency.

## 3. Class diagram

```mermaid
classDiagram
    class VehicleType {
        <<enumeration>>
        BIKE
        CAR
        TRUCK
    }
    class Vehicle {
        <<abstract>>
        -String number
        -VehicleType type
        +getNumber() String
        +getType() VehicleType
    }
    class Bike
    class Car
    class Truck
    class ParkingSpot {
        -int spotId
        -VehicleType type
        -Vehicle vehicle
        +isFree() boolean
        +park(Vehicle)
        +removeVehicle()
    }
    class Ticket {
        -int ticketId
        -Vehicle vehicle
        -ParkingSpot spot
        -long entryTime
    }
    class ParkingLot {
        -List~ParkingSpot~ spots
        -Map~Integer,Ticket~ activeTickets
        -int nextTicketId
        +parkVehicle(Vehicle, long) Ticket
        +unparkVehicle(int, long) int
        +showStatus()
        -findFreeSpot(VehicleType) ParkingSpot
        -calculateFee(VehicleType, long, long) int
    }

    Vehicle <|-- Bike
    Vehicle <|-- Car
    Vehicle <|-- Truck
    Vehicle --> VehicleType
    ParkingSpot --> VehicleType
    ParkingSpot o-- Vehicle : holds 0..1
    Ticket --> Vehicle
    Ticket --> ParkingSpot
    ParkingLot *-- ParkingSpot : has many
    ParkingLot o-- Ticket : active tickets
```

Plain-text version for the whiteboard:

```
                 Vehicle (abstract)          VehicleType (enum)
                 /     |      \              BIKE | CAR | TRUCK
              Bike    Car    Truck

ParkingLot ──has many──► ParkingSpot ──holds 0..1──► Vehicle
     │
     └──keeps map ticketId → Ticket ──► (Vehicle, ParkingSpot, entryTime)
```

### Relationships explained
| Arrow | Meaning | Example |
|-------|---------|---------|
| `<|--` **inheritance (is-a)** | Car **is a** Vehicle | `class Car extends Vehicle` |
| `*--` **composition (strong has-a)** | Spots are created by and live inside the lot | `ParkingLot` builds spots in its constructor |
| `o--` **aggregation (weak has-a)** | Spot holds a vehicle, but the vehicle exists on its own | `spot.park(v)` |
| `-->` **association (uses)** | Ticket refers to a vehicle and a spot | fields in `Ticket` |

## 4. Flow diagrams

### Park (entry)
```mermaid
flowchart TD
    A[Vehicle arrives] --> B[findFreeSpot vehicle.type]
    B --> C{spot found?}
    C -- No --> D[Print 'No spot free'<br/>return null]
    C -- Yes --> E[spot.park vehicle]
    E --> F[new Ticket id, vehicle, spot, entryTime]
    F --> G[activeTickets.put id, ticket]
    G --> H[return ticket]
```

### Unpark (exit)
```mermaid
sequenceDiagram
    actor Driver
    participant Lot as ParkingLot
    participant Spot as ParkingSpot

    Driver->>Lot: unparkVehicle(ticketId, exitTime)
    Lot->>Lot: activeTickets.get(ticketId)
    alt ticket not found
        Lot-->>Driver: -1 (invalid ticket)
    else found
        Lot->>Spot: removeVehicle()
        Lot->>Lot: activeTickets.remove(ticketId)
        Lot->>Lot: calculateFee(type, entry, exit)
        Lot-->>Driver: fee
    end
```

## 5. Code files (`src/`)

| File | What it is | OOP concept |
|------|-----------|-------------|
| `VehicleType.java` | enum BIKE/CAR/TRUCK | enum = fixed set of constants |
| `Vehicle.java` | abstract parent with number + type | abstraction, encapsulation |
| `Bike/Car/Truck.java` | child classes, call `super(...)` | inheritance |
| `ParkingSpot.java` | one slot; `vehicle == null` means free | encapsulation |
| `Ticket.java` | ticket given on entry | simple data class |
| `ParkingLot.java` | all logic: park, unpark, fee, status | single "manager" class |
| `Main.java` | demo run | — |

Key code ideas:
- **`List<ParkingSpot>`** (ArrayList) to store all spots; linear search for the first free one.
- **`Map<Integer, Ticket>`** (HashMap) so exit lookup by ticket id is O(1).
- **Fee rounding up:** `hours = (millis + oneHour - 1) / oneHour` → 61 minutes = 2 hours.
- **`switch` on enum** for the hourly rate.
- Time is passed in as a parameter (`entryTime`, `exitTime`) instead of reading the clock inside →
  makes it easy to test (we simulate 2 hours in `Main` without waiting).

## 6. Run it

```bash
cd 02_lld_parking_lot
javac -d out src/*.java
java -cp out Main
```

Expected output:
```
TN01AB1111 parked at spot 2, ticket #1
TN02CD2222 parked at spot 1, ticket #2
TN03EF3333 parked at spot 3, ticket #3
No CAR spot free for TN04GH4444
TN05IJ5555 parked at spot 4, ticket #4
---- Parking Lot Status ----
Spot 1 [BIKE] : TN02CD2222
Spot 2 [CAR] : TN01AB1111
Spot 3 [CAR] : TN03EF3333
Spot 4 [TRUCK] : TN05IJ5555
TN01AB1111 left spot 2, fee = Rs.60
TN02CD2222 left spot 1, fee = Rs.10
Invalid ticket #99
TN04GH4444 parked at spot 2, ticket #5
---- Parking Lot Status ----
...
```

## 7. Follow-up questions & short answers

| Question | Answer |
|----------|--------|
| Multiple floors? | Add `ParkingFloor` class with its own `List<ParkingSpot>`; `ParkingLot` has `List<ParkingFloor>`. |
| Different pricing rules (weekend, first hour free)? | Make a `FeeStrategy` interface with `calculate(...)`; different classes implement it (**Strategy pattern**). |
| Bike allowed in a car spot if bike spots are full? | Change `findFreeSpot` to try a list of allowed spot types in order. |
| Two cars at two gates at the same time? | Make `parkVehicle` / `unparkVehicle` `synchronized` so two threads don't take the same spot. |
| Only one parking lot object should exist? | **Singleton pattern** (private constructor + static `getInstance()`). |
| Faster free-spot search? | Keep a separate queue of free spots per type → O(1) instead of looping. |
| Payment (cash/card/UPI)? | `Payment` interface with `CashPayment`, `CardPayment`, `UpiPayment` (polymorphism). |

## 8. 30-second summary to say

> "I modelled Vehicle as an abstract class with Bike, Car and Truck as subclasses, and a
> VehicleType enum. ParkingSpot holds at most one vehicle of its type. ParkingLot owns all spots
> in a list and active tickets in a HashMap. On entry it finds the first free matching spot and
> issues a ticket; on exit it looks up the ticket, frees the spot and computes the fee per hour,
> rounding up. To extend it I'd add floors, a FeeStrategy interface for pricing, and
> synchronization for multiple gates."
