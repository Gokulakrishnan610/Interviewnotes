// Parent class for every vehicle. "abstract" = you cannot do new Vehicle(),
// only new Car(), new Bike(), new Truck().
public abstract class Vehicle {

    private String number;      // e.g. "TN01AB1234"
    private VehicleType type;

    public Vehicle(String number, VehicleType type) {
        this.number = number;
        this.type = type;
    }

    public String getNumber() {
        return number;
    }

    public VehicleType getType() {
        return type;
    }
}
