from tkinter import Tk
from base_classes.cinema import Cinema
from gui_classes.cinema_layout import CinemaLayout
from datetime import datetime

def main():
    cinema = Cinema()
    cinema.add_theater(1, 24)
    cinema.add_theater(2, 40)
    cinema.add_movie("Matrix", datetime.strptime("20:10:2025 19:00", "%d:%m:%Y %H:%M"), 1)
    cinema.add_movie("Interstellar", datetime.strptime("20:10:2025 20:30", "%d:%m:%Y %H:%M"), 2)

    root = Tk()
    root.title("Absolute Cinema")
    app = CinemaLayout(cinema, root)
    root.geometry("700x600")
    root.mainloop()

if __name__ == "__main__":
    main()
