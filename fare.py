
MAX_CAPACITY = 45

def is_bus_full(passenger_list):
    return len(passenger_list) >= MAX_CAPACITY


def calculate_fare(base_fare, luggage_weight):
    if luggage_weight > 20:
        extra = (luggage_weight - 20) * 5
        return base_fare + extra
    return base_fare