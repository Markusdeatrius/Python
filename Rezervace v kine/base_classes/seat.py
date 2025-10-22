class Seat:
    def __init__(self, number: int):
        self.number = number
        self.booked = False

    def book(self) -> bool:
        if self.booked:
            return False
        self.booked = True
        return True

    def is_booked(self) -> bool:
        return self.booked
