from .theater import Theater
from .movie import Movie
from datetime import datetime

class Cinema:
    def __init__(self):
        self.theaters: dict[int, Theater] = {}

    def add_theater(self, number: int, seat_count: int):
        if number in self.theaters:
            raise ValueError(f"Sal {number} uz existuje.")
        self.theaters[number] = Theater(number, seat_count)

    def add_movie(self, name: str, dt: datetime, theater_number: int):
        if theater_number not in self.theaters:
            raise ValueError("Tento sal neexistuje.")
        theater = self.theaters[theater_number]
        movie = Movie(name, dt, theater_number, theater.seat_count)
        theater.add_movie(movie)

    def get_all_movies(self) -> list[Movie]:
        movies = []
        for th in self.theaters.values():
            movies.extend(th.list_movies())
        # serazeni podle casu
        movies.sort(key=lambda m: m.dt)
        return movies

    def find_movie(self, dt: datetime, theater_number: int) -> Movie | None:
        th = self.theaters.get(theater_number, None)
        if not th:
            return None
        return th.get_movie(dt)

    def book_seat(self, dt: datetime, theater_number: int, seat_number: int) -> bool:
        movie = self.find_movie(dt, theater_number)
        if not movie:
            raise ValueError("Film nenalezen.")
        return movie.book_seat(seat_number)

    def get_free_seats(self, dt: datetime, theater_number: int):
        movie = self.find_movie(dt, theater_number)
        if not movie:
            raise ValueError("Film nenalezen.")
        return movie.free_seats()

    def get_theater(self, number: int) -> Theater | None:
        return self.theaters.get(number, None)
