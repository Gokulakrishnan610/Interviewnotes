# The ticket given on entry. A dataclass: just data, no behaviour.
from dataclasses import dataclass
from datetime import datetime

from parking_spot import ParkingSpot
from vehicle import Vehicle


@dataclass
class Ticket:
    ticket_id: int
    vehicle: Vehicle
    spot: ParkingSpot
    entry_time: datetime
