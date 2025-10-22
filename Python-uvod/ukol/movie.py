from seat import Seat

class Movie:
    def __init__(self, name, datetime_str, theater_number, seat_count):
        self.name = name
        self.datetime = datetime_str
        self.theater_number = theater_number
        self.seats = [Seat(i+1) for i in range(seat_count)]

    def book_seat(self, seat_number):
        if seat_number < 1 or seat_number > len(self.seats):
            print("Invalid seat number.")
            return
        seat = self.seats[seat_number-1]
        if seat.book():
            print(f"Seat {seat_number} booked for '{self.name}' at {self.datetime}.")
        else:
            print(f"Seat {seat_number} is already taken.")
