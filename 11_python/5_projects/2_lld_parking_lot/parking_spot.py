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
