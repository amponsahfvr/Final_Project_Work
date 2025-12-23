class Passenger:
    def __init__(self, name, seat_number, next_of_kin):
        self.name = name
        self.seat_number = seat_number
        self.next_of_kin = next_of_kin

    def __str__(self):
        return f"{self.name} | Seat: {self.seat_number} | Next of Kin: {self.next_of_kin}"