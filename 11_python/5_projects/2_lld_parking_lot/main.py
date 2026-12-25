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
