// One parking slot. It fits only one vehicle type.
public class ParkingSpot {

    private int spotId;
    private VehicleType type;
    private Vehicle vehicle;     // null = spot is free

    public ParkingSpot(int spotId, VehicleType type) {
        this.spotId = spotId;
        this.type = type;
    }

    public boolean isFree() {
        return vehicle == null;
    }

    public void park(Vehicle v) {
        this.vehicle = v;
    }

    public void removeVehicle() {
        this.vehicle = null;
    }

    public int getSpotId() {
        return spotId;
    }

    public VehicleType getType() {
        return type;
    }

    public Vehicle getVehicle() {
        return vehicle;
    }
}
