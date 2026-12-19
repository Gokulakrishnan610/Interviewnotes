# Demo: build a small lot, park some vehicles, take them out.
# Run from this folder:  python3 main.py
from datetime import datetime, timedelta

from fee_strategy import FlatDayFee
from parking_lot import ParkingLot
from vehicle import make_vehicle


def main():
    lot = ParkingLot(bikes=1, cars=2, trucks=1)
    now = datetime(2026, 12, 19, 10, 0)           # a fixed time, so the output never changes

    t1 = lot.park(make_vehicle("car", "TN01AB1111"), now)
    t2 = lot.park(make_vehicle("bike", "TN02CD2222"), now)
    lot.park(make_vehicle("car", "TN03EF3333"), now)
    lot.park(make_vehicle("car", "TN04GH4444"), now)          # no car spot left
    lot.park(make_vehicle("truck", "TN05IJ5555"), now)
    lot.show_status()

    lot.unpark(t1.ticket_id, now + timedelta(hours=2, seconds=1))   # 2h 1s -> 3 hours
    lot.unpark(t2.ticket_id, now + timedelta(minutes=30))           # 30 min -> 1 hour
    lot.unpark(99, now)                                             # invalid ticket

    lot.park(make_vehicle("car", "TN04GH4444"), now)          # now a car spot is free
    lot.show_status()

    print("---- Weekend: flat Rs.100 a day ----")
    mall = ParkingLot(bikes=0, cars=1, trucks=0, fee_strategy=FlatDayFee(100))
    t = mall.park(make_vehicle("car", "KA09ZZ0001"), now)
    mall.unpark(t.ticket_id, now + timedelta(hours=30))      # 30 hours -> 2 days

    try:
        make_vehicle("plane", "X1")
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
