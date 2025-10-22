from .seat import Seat
from datetime import datetime

class Movie:
    def __init__(self, name: str, dt: datetime, theater_number: int, seat_count: int):
        self.name = name
        self.dt = dt
        self.theater_number = theater_number
        self.seats: list[Seat] = [Seat(i+1) for i in range(seat_count)]

    def book_seat(self, seat_number: int) -> bool:
        if seat_number < 1 or seat_number > len(self.seats):
            return False
        return self.seats[seat_number-1].book()

    def is_seat_booked(self, seat_number: int) -> bool:
        if seat_number < 1 or seat_number > len(self.seats):
            return False
        return self.seats[seat_number-1].is_booked()

    def free_seats(self):
        return [s.number for s in self.seats if not s.is_booked()]
