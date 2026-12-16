// Given to the driver at entry. Needed at exit to find the spot and calculate fee.
public class Ticket {

    private int ticketId;
    private Vehicle vehicle;
    private ParkingSpot spot;
    private long entryTime;      // in milliseconds (System.currentTimeMillis())

    public Ticket(int ticketId, Vehicle vehicle, ParkingSpot spot, long entryTime) {
        this.ticketId = ticketId;
        this.vehicle = vehicle;
        this.spot = spot;
        this.entryTime = entryTime;
    }

    public int getTicketId() {
        return ticketId;
    }

    public Vehicle getVehicle() {
        return vehicle;
    }

    public ParkingSpot getSpot() {
        return spot;
    }

    public long getEntryTime() {
        return entryTime;
    }
}
