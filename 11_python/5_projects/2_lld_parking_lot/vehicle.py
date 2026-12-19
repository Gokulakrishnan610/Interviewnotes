# Vehicles: an Enum for the type, an abstract parent, three children, and a factory.
from abc import ABC
from enum import Enum


class VehicleType(Enum):
    BIKE = "BIKE"
    CAR = "CAR"
    TRUCK = "TRUCK"


class Vehicle(ABC):                       # abstract: nobody makes a plain "Vehicle"
    type: VehicleType

    def __init__(self, number):
        self.number = number

    def __repr__(self):
        return f"{type(self).__name__}({self.number})"


class Bike(Vehicle):
    type = VehicleType.BIKE


class Car(Vehicle):
    type = VehicleType.CAR


class Truck(Vehicle):
    type = VehicleType.TRUCK


_KINDS = {"bike": Bike, "car": Car, "truck": Truck}


def make_vehicle(kind, number):           # Factory: the caller never writes Car(...)
    try:
        return _KINDS[kind.lower()](number)
    except KeyError:
        raise ValueError(f"unknown vehicle type: {kind}") from None
