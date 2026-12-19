# One parking spot. vehicle is None when the spot is free.
from vehicle import VehicleType


class ParkingSpot:

    def __init__(self, spot_id, type_: VehicleType):
        self.spot_id = spot_id
        self.type = type_
        self.vehicle = None

    def is_free(self):
        return self.vehicle is None

    def park(self, vehicle):
        if not self.is_free():
            raise RuntimeError(f"spot {self.spot_id} is taken")
        self.vehicle = vehicle

    def remove_vehicle(self):
        self.vehicle = None
