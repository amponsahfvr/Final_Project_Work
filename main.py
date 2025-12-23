from passenger import Passenger
from fare import is_bus_full, calculate_fare

# Temporary database (Data Persistence)
passengers = []

BASE_FARE = 120  # Accra to Bolgatanga

while True:
    if is_bus_full(passengers):
        print("Bus capacity reached. No more passengers allowed.")
        break

    name = input("Enter passenger name (or 'stop' to end): ")
    if name.lower() == "stop":
        break

    next_of_kin = input("Enter next of kin: ")
    luggage_weight = float(input("Enter luggage weight (kg): "))

    seat_number = len(passengers) + 1

    passenger = Passenger(name, seat_number, next_of_kin)
    passengers.append(passenger)

    fare = calculate_fare(BASE_FARE, luggage_weight)
    print(f"Fare for {name}: GH₵{fare}")
    print("Passenger recorded successfully.\n")

# VIP List using slicing
print("\nVIP LIST (First 5 Passengers):")
for p in passengers[:5]:
    print(p)