# LLD: Design a Parking Lot in Python

The Python version of the [Java parking lot](../../../02_lld_parking_lot/README.md): a classic, small Low-Level Design question. It is plain Python, in memory (no database), and uses easy OOP plus two design patterns (Factory and Strategy).

## 1. The question (as the interviewer says it)
> Design a parking lot. It has spots for **bikes, cars and trucks**. A vehicle can park only in a spot of its own type. On entry the driver gets a **ticket**. On exit the spot is freed and a **fee** is charged per hour (Bike Rs.10, Car Rs.20, Truck Rs.50; part of an hour = a full hour).

## 2. How to answer an LLD question (say these steps aloud)
1. **Clarify requirements**: ask, then write them down.
2. **Nouns → classes**: Vehicle, Car, Bike, Truck, ParkingSpot, Ticket, ParkingLot.
3. **Verbs → methods**: park, unpark, find_free_spot, fee.
4. **Draw the class diagram** (is-a, has-a).
5. **Write the code** for the core flow.
6. **Talk about extensions** (floors, payment, concurrency).

### Requirements we agree on
- A fixed number of spots per type, given when the lot is created.
- Park: take the **first free** spot of the matching type and give a ticket; if there is none, reject.
- Unpark: given a ticket id, free the spot and return the fee.
- Show the status of every spot.
- **Out of scope (say this!):** multiple floors, payment methods, reservations, concurrency.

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
        +number str
        +type VehicleType
    }
    class Bike
    class Car
    class Truck
    class ParkingSpot {
        +spot_id int
        +type VehicleType
        +vehicle Vehicle
        +is_free() bool
        +park(vehicle)
        +remove_vehicle()
    }
    class Ticket {
        <<dataclass>>
        +ticket_id int
        +vehicle Vehicle
        +spot ParkingSpot
        +entry_time datetime
    }
    class FeeStrategy {
        <<abstract>>
        +fee(type, entry, exit) int
    }
    class HourlyFee
    class FlatDayFee
    class ParkingLot {
        -spots list
        -active dict
        -fee_strategy FeeStrategy
        +park(vehicle, time) Ticket
        +unpark(ticket_id, time) int
        +show_status()
        -_find_free_spot(type) ParkingSpot
    }
    Vehicle <|-- Bike
    Vehicle <|-- Car
    Vehicle <|-- Truck
    Vehicle --> VehicleType
    ParkingSpot --> VehicleType
    ParkingSpot o-- Vehicle : holds 0..1
    Ticket --> Vehicle
    Ticket --> ParkingSpot
    ParkingLot *-- ParkingSpot : owns many
    ParkingLot o-- Ticket : active tickets
    FeeStrategy <|-- HourlyFee
    FeeStrategy <|-- FlatDayFee
    ParkingLot o-- FeeStrategy
```

| Arrow | Meaning | In this code |
|---|---|---|
| `<\|--` inheritance (is-a) | Car **is a** Vehicle | `class Car(Vehicle)` |
| `*--` composition (strong has-a) | Spots are created by and live inside the lot | `ParkingLot.__init__` builds them |
| `o--` aggregation (weak has-a) | A spot holds a vehicle that exists on its own | `spot.park(vehicle)` |
| `-->` association (uses) | A ticket refers to a vehicle and a spot | fields of `Ticket` |

## 4. Flows

### Park (entry)

```mermaid
flowchart TD
    A[Vehicle arrives] --> B[_find_free_spot vehicle.type]
    B --> C{spot found?}
    C -- No --> D[print No spot free<br/>return None]
    C -- Yes --> E[spot.park vehicle]
    E --> F[Ticket id, vehicle, spot, entry_time]
    F --> G["active[id] = ticket"]
    G --> H[return ticket]
```

### Unpark (exit)

```mermaid
sequenceDiagram
    actor Driver
    participant Lot as ParkingLot
    participant Spot as ParkingSpot
    participant Fee as FeeStrategy
    Driver->>Lot: unpark(ticket_id, exit_time)
    Lot->>Lot: active.pop(ticket_id, None)
    alt ticket not found
        Lot-->>Driver: -1 (invalid ticket)
    else found
        Lot->>Spot: remove_vehicle()
        Lot->>Fee: fee(type, entry, exit)
        Fee-->>Lot: amount
        Lot-->>Driver: fee
    end
```

## 5. Code files

| File | What it is | Concept |
|---|---|---|
| `vehicle.py` | `VehicleType` enum, abstract `Vehicle`, `Bike`/`Car`/`Truck`, `make_vehicle()` | Enum, inheritance, class attributes, **Factory** |
| `parking_spot.py` | One spot; `vehicle is None` means free | Encapsulation |
| `ticket.py` | The ticket | `@dataclass` |
| `fee_strategy.py` | `HourlyFee`, `FlatDayFee` behind `FeeStrategy` | **Strategy**, `abc` |
| `parking_lot.py` | Park, unpark, status | Composition, dict for O(1) lookup |
| `main.py` | The demo | — |

Key ideas in the code:
- **`self.spots` is a list**, searched for the first free spot with `next(generator, None)`.
- **`self.active` is a dict** `ticket_id → Ticket`, so exit is O(1); `dict.pop(key, None)` removes and returns it, or `None`.
- **Fee rounding up:** `math.ceil(seconds / 3600)`, so 61 minutes = 2 hours; `max(1, ...)` makes the minimum 1 hour.
- **Time is passed in** (`entry_time`, `exit_time`) instead of calling `datetime.now()` inside. The demo uses a fixed date, so its output never changes, and tests can "wait" 2 hours instantly.
- **The fee rule is a Strategy**: the weekend mall lot passes `FlatDayFee(100)` and no line of `ParkingLot` changes.

## 6. Run it

```bash
cd 11_python/5_projects/2_lld_parking_lot
python3 main.py
```

Output (Python 3.10 or newer):

```text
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
Spot 1 [BIKE] : FREE
Spot 2 [CAR] : TN04GH4444
Spot 3 [CAR] : TN03EF3333
Spot 4 [TRUCK] : TN05IJ5555
---- Weekend: flat Rs.100 a day ----
KA09ZZ0001 parked at spot 1, ticket #1
KA09ZZ0001 left spot 1, fee = Rs.200
unknown vehicle type: plane
```

## 7. Follow-up questions and short answers

| Question | Answer |
|---|---|
| Multiple floors? | A `ParkingFloor` class with its own list of spots; `ParkingLot` holds a list of floors. |
| Different pricing (weekend, first hour free)? | Already done: a new `FeeStrategy` subclass (**Strategy pattern**). |
| A bike in a car spot when bike spots are full? | `_find_free_spot` tries a list of allowed types in order: `{BIKE: [BIKE, CAR], ...}`. |
| Two gates at the same time? | Guard `park`/`unpark` with a `threading.Lock` so two threads can't take the same spot. |
| Only one parking lot object? | **Singleton**: override `__new__`, or create one lot in a module and import it. |
| Faster free-spot search? | Keep a `deque` (or a heap, for "nearest spot") of free spots per type: O(1) instead of a loop. |
| Payment (cash/card/UPI)? | A `Payment` ABC with `CashPayment`, `CardPayment`, `UpiPayment` (polymorphism, Strategy again). |
| Save data across restarts? | Add a DAO with SQLite, like the [MVC project](../1_mvc_student_app/README.md). |

## 8. 30-second summary to say
> "I modelled Vehicle as an abstract class with Bike, Car and Truck, and a VehicleType enum; `make_vehicle` is a small factory. ParkingSpot holds at most one vehicle of its type. ParkingLot owns the spots in a list and active tickets in a dict for O(1) exit. On entry it finds the first free matching spot and issues a ticket; on exit it frees the spot and asks a FeeStrategy for the fee, rounding hours up. To extend it I'd add floors, more fee strategies, and a lock for multiple gates."
