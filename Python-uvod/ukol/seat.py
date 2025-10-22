class Seat:
    def __init__(self, number):
        self.number = number
        self.booked = False

    def book(self):
        if self.booked:
            return False
        self.booked = True
        return True
