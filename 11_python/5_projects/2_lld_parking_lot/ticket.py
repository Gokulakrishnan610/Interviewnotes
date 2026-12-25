# Given to the driver at entry. Needed at exit to find the spot and the fee.
class Ticket:

    def __init__(self, ticket_id, vehicle, spot, entry_time):
        self.id = ticket_id
        self.vehicle = vehicle
        self.spot = spot
        self.entry_time = entry_time        # in minutes
