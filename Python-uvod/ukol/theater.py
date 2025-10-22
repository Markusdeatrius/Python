from movie import Movie

class Theater:
    def __init__(self, number, seat_count):
        self.number = number
        self.seat_count = seat_count
        self.movies = {}  # {datetime_str: Movie}

    def add_movie(self, movie):
        self.movies[movie.datetime] = movie

    def book_seat(self, datetime_str, seat_number):
        if datetime_str not in self.movies:
            print("Movie not found in this theater.")
            return
        self.movies[datetime_str].book_seat(seat_number)

    def get_movies_by_name(self, name):
        return [m.datetime for m in self.movies.values() if m.name == name]

    def get_movie(self, datetime_str):
        return self.movies.get(datetime_str, None)
