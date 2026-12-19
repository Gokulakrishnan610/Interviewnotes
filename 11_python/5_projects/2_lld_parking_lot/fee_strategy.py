# Strategy pattern: HOW the fee is calculated can be swapped without touching ParkingLot.
import math
from abc import ABC, abstractmethod

from vehicle import VehicleType

HOURLY_RATE = {VehicleType.BIKE: 10, VehicleType.CAR: 20, VehicleType.TRUCK: 50}


class FeeStrategy(ABC):
    @abstractmethod
    def fee(self, vehicle_type, entry, exit_): ...


class HourlyFee(FeeStrategy):
    """Rate per hour; any part of an hour counts as a full hour; minimum 1 hour."""

    def fee(self, vehicle_type, entry, exit_):
        hours = max(1, math.ceil((exit_ - entry).total_seconds() / 3600))
        return hours * HOURLY_RATE[vehicle_type]


class FlatDayFee(FeeStrategy):
    """One price for the whole day, for example for a mall on weekends."""

    def __init__(self, price):
        self.price = price

    def fee(self, vehicle_type, entry, exit_):
        days = max(1, math.ceil((exit_ - entry).total_seconds() / 86400))
        return days * self.price
