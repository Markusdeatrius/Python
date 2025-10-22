from datetime import datetime

class Theater:
    def __init__(self, number, seat_count):
        self.number = number
        self.seat_count = seat_count

class Movie:
    def __init__(self, name, dt, theater):
        self.name = name
        self.dt = dt
        self.theater = theater
        self.booked_seats = set()  # zabraná místa

class Cinema:
    def __init__(self):
        self.theaters = {}
        self.movies = []

    def add_theater(self, number, seats):
        self.theaters[number] = Theater(number, seats)
        print(f"Sál {number} s kapacitou {seats} míst přidán.")

    def add_movie(self, name, dt, theater_number):
        if theater_number not in self.theaters:
            print("Tento sál neexistuje!")
            return
        movie = Movie(name, dt, theater_number)
        self.movies.append(movie)
        print(f"Film '{name}' byl přidán do sálu {theater_number} v {dt}.")

    def get_movie(self, dt, theater_number):
        for m in self.movies:
            if m.dt.strftime("%d:%m:%Y %H:%M") == dt and m.theater == theater_number:
                return f"{m.name} ({dt}) v sále {theater_number}"
        return "Film nenalezen."

    def get_movies(self, theater_number, name):
        return [m.name for m in self.movies if m.theater == theater_number and m.name == name]

    def book_seat(self, dt, theater_number, seat):
        for m in self.movies:
            if m.dt.strftime("%d:%m:%Y %H:%M") == dt and m.theater == theater_number:
                theater = self.theaters[theater_number]
                if seat < 1 or seat > theater.seat_count:
                    print("Neplatné číslo sedadla.")
                    return
                if seat in m.booked_seats:
                    print("Sedadlo už je obsazené.")
                else:
                    m.booked_seats.add(seat)
                    print(f"Sedadlo {seat} rezervováno na film {m.name}.")
                # zobrazíme volná místa
                free = [s for s in range(1, theater.seat_count+1) if s not in m.booked_seats]
                print("Volná místa:", free)
                return
        print("Film nenalezen.")
