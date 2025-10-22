from cinema import Cinema
from datetime import datetime


def main():
    cinema = Cinema()

    while True:
        print("You can select from the following options:")
        print("1. add_theater, 2.add_movie, 3.booking, 4.get_movies 5.get_movie, 6.exit")
        command = input("Your command: ")

        if command == "add_theater":
            number = int(input("theater number: "))
            seats = int(input("seat count: "))
            cinema.add_theater(number, seats)

        elif command == "add_movie":
            name = input("movie name: ")

            while True:
                try:
                    dt = datetime.strptime(input("date of movie: "), "%d:%m:%Y %H:%M")
                    theater = int(input("theater number: "))
                    cinema.add_movie(name, dt, theater)
                    break
                except ValueError:
                    print("Špatný formát! Zadej znovu (dd:mm:YYYY HH:MM).")


        elif command == "booking":
            dt = input("datetime: ")
            theater = int(input("theater number: "))
            seat = int(input("seat number: "))
            cinema.book_seat(dt, theater, seat)

        elif command == "get_movies":
            theater = int(input("theater number: "))
            name = input("movie name: ")
            movies = cinema.get_movies(theater, name)
            for m in movies:
                print(m)

        elif command == "get_movie":
            dt = input("datetime: ")
            theater = int(input("theater number: "))
            details = cinema.get_movie(dt, theater)
            print(details)

        elif command == "exit":
            print("Exiting program...")
            break

        else:
            print("Unknown command")

if __name__ == "__main__":
    main()
