from .movie import Movie
from datetime import datetime

class Theater:
    def __init__(self, number: int, seat_count: int):
        self.number = number
        self.seat_count = seat_count
        self.movies: dict[datetime, Movie] = {}

    def add_movie(self, movie: Movie):
        if movie.dt in self.movies:
            raise ValueError("V tomto case uz je v sale zapsan jiny film.")
        self.movies[movie.dt] = movie

    def get_movie(self, dt: datetime) -> Movie | None:
        return self.movies.get(dt, None)

    def get_movies_by_name(self, name: str):
        return [m for m in self.movies.values() if m.name == name]

    def list_movies(self):
        return list(self.movies.values())
