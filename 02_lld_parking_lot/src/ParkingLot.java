import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

// The main class that controls everything: find spot, park, unpark, fee.
public class ParkingLot {

    private List<ParkingSpot> spots = new ArrayList<ParkingSpot>();
    private Map<Integer, Ticket> activeTickets = new HashMap<Integer, Ticket>();
    private int nextTicketId = 1;

    // Create the spots when the lot is built
    public ParkingLot(int bikeSpots, int carSpots, int truckSpots) {
        int id = 1;
        for (int i = 0; i < bikeSpots; i++) {
            spots.add(new ParkingSpot(id++, VehicleType.BIKE));
        }
        for (int i = 0; i < carSpots; i++) {
            spots.add(new ParkingSpot(id++, VehicleType.CAR));
        }
        for (int i = 0; i < truckSpots; i++) {
            spots.add(new ParkingSpot(id++, VehicleType.TRUCK));
        }
    }

    // ENTRY: find a free spot of the same type, park, give a ticket
    public Ticket parkVehicle(Vehicle v, long entryTime) {
        ParkingSpot spot = findFreeSpot(v.getType());
        if (spot == null) {
            System.out.println("No " + v.getType() + " spot free for " + v.getNumber());
            return null;
        }
        spot.park(v);
        Ticket ticket = new Ticket(nextTicketId++, v, spot, entryTime);
        activeTickets.put(ticket.getTicketId(), ticket);
        System.out.println(v.getNumber() + " parked at spot " + spot.getSpotId()
                + ", ticket #" + ticket.getTicketId());
        return ticket;
    }

    // EXIT: take ticket, free the spot, return the fee
    public int unparkVehicle(int ticketId, long exitTime) {
        Ticket ticket = activeTickets.get(ticketId);
        if (ticket == null) {
            System.out.println("Invalid ticket #" + ticketId);
            return -1;
        }
        ticket.getSpot().removeVehicle();
        activeTickets.remove(ticketId);

        int fee = calculateFee(ticket.getVehicle().getType(), ticket.getEntryTime(), exitTime);
        System.out.println(ticket.getVehicle().getNumber() + " left spot "
                + ticket.getSpot().getSpotId() + ", fee = Rs." + fee);
        return fee;
    }

    // Fee = hours * rate. Any part of an hour counts as a full hour. Minimum 1 hour.
    private int calculateFee(VehicleType type, long entryTime, long exitTime) {
        long millis = exitTime - entryTime;
        long oneHour = 60L * 60 * 1000;
        long hours = (millis + oneHour - 1) / oneHour;   // round UP
        if (hours < 1) {
            hours = 1;
        }

        int rate;
        switch (type) {
            case BIKE:
                rate = 10;
                break;
            case CAR:
                rate = 20;
                break;
            default:
                rate = 50; // TRUCK
        }
        return (int) hours * rate;
    }

    private ParkingSpot findFreeSpot(VehicleType type) {
        for (ParkingSpot spot : spots) {
            if (spot.getType() == type && spot.isFree()) {
                return spot;
            }
        }
        return null;
    }

    public void showStatus() {
        System.out.println("---- Parking Lot Status ----");
        for (ParkingSpot spot : spots) {
            String who = spot.isFree() ? "FREE" : spot.getVehicle().getNumber();
            System.out.println("Spot " + spot.getSpotId() + " [" + spot.getType() + "] : " + who);
        }
    }
}
