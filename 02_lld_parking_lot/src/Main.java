// Demo: build a small lot, park some vehicles, take them out.
public class Main {
    public static void main(String[] args) {
        ParkingLot lot = new ParkingLot(1, 2, 1);   // 1 bike, 2 car, 1 truck spot

        long now = System.currentTimeMillis();
        long hour = 60L * 60 * 1000;

        Ticket t1 = lot.parkVehicle(new Car("TN01AB1111"), now);
        Ticket t2 = lot.parkVehicle(new Bike("TN02CD2222"), now);
        lot.parkVehicle(new Car("TN03EF3333"), now);
        lot.parkVehicle(new Car("TN04GH4444"), now);         // no car spot left
        lot.parkVehicle(new Truck("TN05IJ5555"), now);

        lot.showStatus();

        lot.unparkVehicle(t1.getTicketId(), now + 2 * hour + 1000); // 2h 1s -> 3 hours
        lot.unparkVehicle(t2.getTicketId(), now + 30 * 60 * 1000);  // 30 min -> 1 hour
        lot.unparkVehicle(99, now);                                 // invalid ticket

        lot.parkVehicle(new Car("TN04GH4444"), now);         // now a car spot is free
        lot.showStatus();
    }
}
