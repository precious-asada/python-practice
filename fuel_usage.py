def main():
    odometer = float(input("Enter the odometer reading at the start of the trip: "))
    odometer2 = float(input("Enter the odometer reading at the end of the trip: "))
    fuel = float(input("Enter the amount of fuel used (in gallons): "))
    mpg = miles_per_gallon(odometer, odometer2, fuel)
    ip100km = ip100k_from_mpg(mpg)
    print(f"Miles per gallon: {mpg:.2f}")
    print(f"Liters per 100 kilometers: {ip100km:.2f}")

def miles_per_gallon(odometer, odometer2, fuel):
    """compute and return the average number of miles that a vehicle traveled per gallon of fuel
    parameters: odometer, odometer2, fuel
    return: miles per gallon
    """
    fuel_efficiency = (odometer2 - odometer) / fuel
    return fuel_efficiency
def ip100k_from_mpg(mpg):
    """compute and return the number of liters per 100 kilometers from miles per gallon
    parameters: mpg
    return: liters per 100 kilometers
    """
    ip100k = 235.215 / mpg
    return ip100k

main()
