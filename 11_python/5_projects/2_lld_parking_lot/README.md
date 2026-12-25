# LLD: Design a Parking Lot in Python (simple version)

The Python version of the [Java parking lot](../../../02_lld_parking_lot/README.md). It uses only the basics: **classes, objects, inheritance, lists, a dictionary, `if` and `for`**. There is nothing to install, no database, and no import except our own files.

If any word here is new, read the [OOP section](../../6_oops/01_class_object_init_self.md) first.

## 1. The question (as the interviewer says it)
> Design a parking lot. It has spots for **bikes, cars and trucks**. A vehicle can park only in a spot of its own type. On entry the driver gets a **ticket**. On exit the spot is freed and a **fee** is charged per hour (Bike Rs.10, Car Rs.20, Truck Rs.50; part of an hour = a full hour).

## 2. How to answer an LLD question (say these steps aloud)
1. **Clarify requirements**: ask, then write them down.
2. **Nouns become classes**: Vehicle, Bike, Car, Truck, ParkingSpot, Ticket, ParkingLot.
3. **Verbs become methods**: park, unpark, find a free spot, calculate the fee.
4. **Draw the class diagram** (is-a, has-a).
5. **Write the code**, smallest class first.
6. **Talk about extensions** (floors, payment).

**Requirements we agree on**
- A fixed number of spots for each type.
- Park: take the first free spot of the same type and give a ticket. If there is none, reject.
- Unpark: check the ticket, free the spot and return the fee.
- Show the status of every spot.
- Out of scope (say this!): floors, payment methods, reservations.

## 3. Class diagram

```mermaid
classDiagram
    class Vehicle {
        +number
        +type
        +rate()
    }
    class Bike {
        +rate() 10
    }
    class Car {
        +rate() 20
    }
    class Truck {
        +rate() 50
    }
    class ParkingSpot {
        +id
        +type
        +vehicle
        +is_free()
        +park(vehicle)
        +leave()
    }
    class Ticket {
        +id
        +vehicle
        +spot
        +entry_time
    }
    class ParkingLot {
        +spots list
        +tickets dict
        +park(vehicle, entry_time)
        +unpark(ticket_id, exit_time)
        +find_free_spot(type)
        +calculate_fee(ticket, exit_time)
        +show_status()
    }
    Vehicle <|-- Bike
    Vehicle <|-- Car
    Vehicle <|-- Truck
    ParkingLot *-- ParkingSpot : has many
    ParkingLot o-- Ticket : has many
    ParkingSpot o-- Vehicle : holds one or none
    Ticket --> Vehicle
    Ticket --> ParkingSpot
```

| Arrow | Meaning | In this code |
|---|---|---|
| Triangle | **is-a** | `class Car(Vehicle)`: a Car is a Vehicle |
| Diamond | **has-a** | `self.spots = []`: a ParkingLot has spots |
| Plain arrow | **uses** | `ticket.vehicle`: a Ticket points to a vehicle |

## 4. The code, class by class

### Step 1: `vehicle.py` (inheritance)

```python
# Parent class: what every vehicle has.
class Vehicle:

    def __init__(self, number, vehicle_type):
        self.number = number        # "TN01AB1111"
        self.type = vehicle_type            # "BIKE", "CAR" or "TRUCK"

    def rate(self):                 # price for one hour; each child gives its own
        return 0


# Child classes: a Bike IS A Vehicle.
class Bike(Vehicle):

    def __init__(self, number):
        super().__init__(number, "BIKE")

    def rate(self):
        return 10


class Car(Vehicle):

    def __init__(self, number):
        super().__init__(number, "CAR")

    def rate(self):
        return 20


class Truck(Vehicle):

    def __init__(self, number):
        super().__init__(number, "TRUCK")

    def rate(self):
        return 50
```

- `Vehicle` holds what is common. `Bike`, `Car` and `Truck` only say what is **different**: the type and the rate.
- `super().__init__(number, "BIKE")` lets the parent save the data.
- `rate()` is **overridden** in every child.

### Step 2: `parking_spot.py` (encapsulation)

```python
# One parking spot. It fits only one type of vehicle.
class ParkingSpot:

    def __init__(self, spot_id, spot_type):
        self.id = spot_id
        self.type = spot_type
        self.vehicle = None         # None = the spot is free

    def is_free(self):
        return self.vehicle is None

    def park(self, vehicle):
        self.vehicle = vehicle

    def leave(self):
        self.vehicle = None
```

- `vehicle` is `None` when the spot is free. No extra true/false variable is needed.
- Other classes don't touch `vehicle` to change it. They call `park` and `leave`.

### Step 3: `ticket.py`

```python
# Given to the driver at entry. Needed at exit to find the spot and the fee.
class Ticket:

    def __init__(self, ticket_id, vehicle, spot, entry_time):
        self.id = ticket_id
        self.vehicle = vehicle
        self.spot = spot
        self.entry_time = entry_time        # in minutes
```

A ticket remembers three things: **which** vehicle, **where** it is, and **when** it came.

### Step 4: `parking_lot.py` (the main class)

```python
# The main class: it has all the spots and tickets.
from parking_spot import ParkingSpot
from ticket import Ticket


class ParkingLot:

    def __init__(self, bikes, cars, trucks):
        self.spots = []             # all ParkingSpot objects
        self.tickets = {}           # ticket id -> Ticket
        self.next_ticket_id = 1

        self.add_spots("BIKE", bikes)
        self.add_spots("CAR", cars)
        self.add_spots("TRUCK", trucks)

    def add_spots(self, spot_type, count):
        for i in range(count):
            spot_id = len(self.spots) + 1
            self.spots.append(ParkingSpot(spot_id, spot_type))

    def find_free_spot(self, vehicle_type):
        for spot in self.spots:
            if spot.type == vehicle_type and spot.is_free():
                return spot
        return None                 # no free spot of this type

    # ENTRY: find a spot, park, give a ticket
    def park(self, vehicle, entry_time):
        spot = self.find_free_spot(vehicle.type)
        if spot is None:
            print("No", vehicle.type, "spot free for", vehicle.number)
            return None

        spot.park(vehicle)
        ticket = Ticket(self.next_ticket_id, vehicle, spot, entry_time)
        self.tickets[ticket.id] = ticket
        self.next_ticket_id += 1
        print(f"{vehicle.number} parked at spot {spot.id}, ticket {ticket.id}")
        return ticket

    # EXIT: check the ticket, free the spot, return the fee
    def unpark(self, ticket_id, exit_time):
        if ticket_id not in self.tickets:
            print("Invalid ticket", ticket_id)
            return None

        ticket = self.tickets[ticket_id]
        ticket.spot.leave()
        del self.tickets[ticket_id]

        fee = self.calculate_fee(ticket, exit_time)
        print(f"{ticket.vehicle.number} left spot {ticket.spot.id}, fee Rs.{fee}")
        return fee

    # Part of an hour counts as a full hour. Minimum 1 hour.
    def calculate_fee(self, ticket, exit_time):
        minutes = exit_time - ticket.entry_time
        hours = minutes // 60
        if minutes % 60 > 0:
            hours += 1
        if hours == 0:
            hours = 1
        return hours * ticket.vehicle.rate()

    def show_status(self):
        print("---- Parking Lot ----")
        for spot in self.spots:
            if spot.is_free():
                print(f"Spot {spot.id} [{spot.type}] : FREE")
            else:
                print(f"Spot {spot.id} [{spot.type}] : {spot.vehicle.number}")
```

- **`self.spots` is a list**: a `for` loop finds the first free one.
- **`self.tickets` is a dictionary** (`ticket id → Ticket`): at exit we find the ticket at once, without a loop.
- **Fee:** `minutes // 60` gives the full hours. If minutes are left over (`% 60`), add one more hour.
- **Polymorphism:** `ticket.vehicle.rate()` gives 10, 20 or 50. There is no `if type == "CAR"` anywhere in the fee.

### Step 5: `main.py` (try it)

```python
# Demo. Run from this folder:  python3 main.py
# Time is written in minutes to keep it simple: 0 = opening time, 60 = one hour later.
from parking_lot import ParkingLot
from vehicle import Bike, Car, Truck

lot = ParkingLot(1, 2, 1)                   # 1 bike, 2 car and 1 truck spot

lot.park(Car("TN01AB1111"), 0)              # ticket 1
lot.park(Bike("TN02CD2222"), 0)             # ticket 2
lot.park(Car("TN03EF3333"), 0)              # ticket 3
lot.park(Car("TN04GH4444"), 10)             # both car spots are full
lot.park(Truck("TN05IJ5555"), 10)           # ticket 4
lot.show_status()

lot.unpark(1, 125)                          # 2 h 5 min -> 3 hours x 20
lot.unpark(2, 30)                           # 30 min    -> 1 hour  x 10
lot.unpark(99, 130)                         # no such ticket

lot.park(Car("TN04GH4444"), 130)            # now a car spot is free
lot.show_status()
```

## 5. Output

```bash
cd 11_python/5_projects/2_lld_parking_lot
python3 main.py
```

```text
TN01AB1111 parked at spot 2, ticket 1
TN02CD2222 parked at spot 1, ticket 2
TN03EF3333 parked at spot 3, ticket 3
No CAR spot free for TN04GH4444
TN05IJ5555 parked at spot 4, ticket 4
---- Parking Lot ----
Spot 1 [BIKE] : TN02CD2222
Spot 2 [CAR] : TN01AB1111
Spot 3 [CAR] : TN03EF3333
Spot 4 [TRUCK] : TN05IJ5555
TN01AB1111 left spot 2, fee Rs.60
TN02CD2222 left spot 1, fee Rs.10
Invalid ticket 99
TN04GH4444 parked at spot 2, ticket 5
---- Parking Lot ----
Spot 1 [BIKE] : FREE
Spot 2 [CAR] : TN04GH4444
Spot 3 [CAR] : TN03EF3333
Spot 4 [TRUCK] : TN05IJ5555
```

### The fee, step by step

| Vehicle | In | Out | Minutes | `// 60` | `% 60` | Hours charged | Rate | Fee |
|---|---|---|---|---|---|---|---|---|
| Car TN01AB1111 | 0 | 125 | 125 | 2 | 5 | 3 | 20 | **60** |
| Bike TN02CD2222 | 0 | 30 | 30 | 0 | 30 | 1 | 10 | **10** |

### What is inside after the first five arrivals

| Spot | Type | `vehicle` | Ticket |
|---|---|---|---|
| 1 | BIKE | TN02CD2222 | 2 |
| 2 | CAR | TN01AB1111 | 1 |
| 3 | CAR | TN03EF3333 | 3 |
| 4 | TRUCK | TN05IJ5555 | 4 |

TN04GH4444 got no ticket, because both car spots were full.

## 6. Flow

```mermaid
flowchart TD
    A[Vehicle arrives] --> B[find_free_spot]
    B --> C{Spot found?}
    C -- No --> D[print No spot free]
    C -- Yes --> E[Park in the spot]
    E --> F[Make a ticket and save it]
    F --> G[Driver leaves with the ticket id]
    G --> H{Is the ticket valid?}
    H -- No --> I[print Invalid ticket]
    H -- Yes --> J[Free the spot, delete the ticket]
    J --> K[Hours x rate = fee]
```

## 7. Where are the four pillars?

| Pillar | In this project |
|---|---|
| Encapsulation | A spot changes only through `park()` and `leave()` |
| Inheritance | `Bike`, `Car`, `Truck` from `Vehicle` |
| Polymorphism | `vehicle.rate()` |
| Abstraction | `main.py` calls only `park` and `unpark`, and doesn't see how a spot is found |

## 8. Follow-up questions and short answers

| Question | Answer |
|---|---|
| Add a bus? | One new class `Bus(Vehicle)` with its `rate()`, and one more `add_spots` line. The fee code doesn't change. |
| Multiple floors? | A `Floor` class with its own list of spots. `ParkingLot` has a list of floors. |
| Bike in a car spot when bike spots are full? | If `find_free_spot("BIKE")` gives `None`, call `find_free_spot("CAR")`. |
| Stop anyone from creating a plain `Vehicle`? | Make it an [abstract class](../../6_oops/06_abstraction.md) with `ABC`. |
| Use the real clock? | `import time` and pass `int(time.time() // 60)`, which is the time in minutes. |
| Different prices on weekends? | Move the fee into its own class, the [Strategy pattern](../../4_lld_design_patterns/08_strategy.md). |
| Two gates at the same time? | Use a [lock](../../6_oops/09_threads_functional_type_hints.md) so two cars can't take the same spot. |
| Keep the data after closing the program? | Save it in a database, like the [student app](../1_mvc_student_app/README.md). |

## 9. 30-second summary to say
> "I made a parent class Vehicle with Bike, Car and Truck as children. Each child gives its own hourly rate. A ParkingSpot holds one vehicle or None. The ParkingLot has a list of spots and a dictionary of active tickets. On entry it finds the first free spot of the same type and gives a ticket. On exit it finds the ticket in the dictionary, frees the spot, rounds the hours up and multiplies by the vehicle's rate. To add a new vehicle type, I only add one class."
