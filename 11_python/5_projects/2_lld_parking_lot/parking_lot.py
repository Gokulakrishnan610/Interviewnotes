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
