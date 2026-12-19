# The main class: owns the spots, finds a free one, parks, unparks, charges.
from fee_strategy import FeeStrategy, HourlyFee
from parking_spot import ParkingSpot
from ticket import Ticket
from vehicle import VehicleType


class ParkingLot:

    def __init__(self, bikes, cars, trucks, fee_strategy: FeeStrategy | None = None):
        self.spots = []                         # composition: the lot creates and owns its spots
        counts = [(VehicleType.BIKE, bikes), (VehicleType.CAR, cars), (VehicleType.TRUCK, trucks)]
        for type_, n in counts:
            for _ in range(n):
                self.spots.append(ParkingSpot(len(self.spots) + 1, type_))
        self.active = {}                        # ticket_id -> Ticket, O(1) lookup on exit
        self.next_ticket = 1
        self.fee_strategy = fee_strategy or HourlyFee()

    def _find_free_spot(self, type_):
        return next((s for s in self.spots if s.type == type_ and s.is_free()), None)

    def park(self, vehicle, entry_time):
        spot = self._find_free_spot(vehicle.type)
        if spot is None:
            print(f"No {vehicle.type.value} spot free for {vehicle.number}")
            return None
        spot.park(vehicle)
        ticket = Ticket(self.next_ticket, vehicle, spot, entry_time)
        self.active[ticket.ticket_id] = ticket
        self.next_ticket += 1
        print(f"{vehicle.number} parked at spot {spot.spot_id}, ticket #{ticket.ticket_id}")
        return ticket

    def unpark(self, ticket_id, exit_time):
        ticket = self.active.pop(ticket_id, None)
        if ticket is None:
            print(f"Invalid ticket #{ticket_id}")
            return -1
        ticket.spot.remove_vehicle()
        fee = self.fee_strategy.fee(ticket.vehicle.type, ticket.entry_time, exit_time)
        print(f"{ticket.vehicle.number} left spot {ticket.spot.spot_id}, fee = Rs.{fee}")
        return fee

    def show_status(self):
        print("---- Parking Lot Status ----")
        for s in self.spots:
            who = "FREE" if s.is_free() else s.vehicle.number
            print(f"Spot {s.spot_id} [{s.type.value}] : {who}")
