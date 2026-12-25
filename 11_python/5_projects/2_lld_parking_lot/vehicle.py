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
