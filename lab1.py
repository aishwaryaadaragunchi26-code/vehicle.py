vehicle_type = input("Enter vehicle type (two-wheeler/four-wheeler/heavy): ").lower()
hours = float(input("Enter parking duration in hours: "))

rates = {"two-wheeler": 20, "four-wheeler": 50, "heavy": 100}
if vehicle_type in rates and hours >= 0:
    fee = rates[vehicle_type] * hours
    print("\nVehicle type:", vehicle_type)
    print("Parking duration:", hours, "hours")
    print("Total parking fee: Rs.", fee)
else:
    print("Invalid vehicle type or duration.")
