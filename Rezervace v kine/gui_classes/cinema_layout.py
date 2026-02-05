from tkinter import *
from tkinter import messagebox
from datetime import datetime
from ../base_classes.cinema import Cinema
from base_layout import BaseLayout

DEFAULT_COLUMNS = 8  # kolik sloupcu bude v rozlozeni sedadel

class CinemaLayout:
    def __init__(self, cinema: Cinema, window: Tk):
        super().__init__(window, on_close)
        self.cinema = cinema
        self.window = window
        self.cinema = cinema
        self.window = window

        self.frame = Frame(self.window, padx=10, pady=10)
        self.frame.pack(fill="both", expand=True)

        Label(self.frame, text="Absolute Cinema", font=("Arial", 20, "bold")).pack(pady=6)

        #  Přidani salu 
        frm_th = Frame(self.frame)
        frm_th.pack(fill="x", pady=4)
        Label(frm_th, text="Sal cislo:").grid(row=0, column=0, sticky="w")
        self.theater_number_entry = Entry(frm_th, width=8)
        self.theater_number_entry.grid(row=0, column=1, padx=4)
        Label(frm_th, text="Pocet mist:").grid(row=0, column=2, sticky="w", padx=(10,0))
        self.seat_count_entry = Entry(frm_th, width=8)
        self.seat_count_entry.grid(row=0, column=3, padx=4)
        Button(frm_th, text="Přidat sal", command=self.add_theater).grid(row=0, column=4, padx=8)

        #  Přidani filmu 
        frm_mv = Frame(self.frame)
        frm_mv.pack(fill="x", pady=6)
        Label(frm_mv, text="Nazev filmu:").grid(row=0, column=0, sticky="w")
        self.movie_name_entry = Entry(frm_mv, width=20)
        self.movie_name_entry.grid(row=0, column=1, padx=4)
        Label(frm_mv, text="Datum (dd:mm:YYYY HH:MM):").grid(row=0, column=2, sticky="w", padx=(10,0))
        self.movie_dt_entry = Entry(frm_mv, width=18)
        self.movie_dt_entry.grid(row=0, column=3, padx=4)
        Label(frm_mv, text="Sal c.:").grid(row=0, column=4, sticky="w", padx=(10,0))
        self.movie_theater_entry = Entry(frm_mv, width=6)
        self.movie_theater_entry.grid(row=0, column=5, padx=4)
        Button(frm_mv, text="Přidat film", command=self.add_movie).grid(row=0, column=6, padx=8)

        #  Výpis filmu (listbox) 
        lbl = Label(self.frame, text="Filmy (vyber pro zobrazeni sedadel):")
        lbl.pack(anchor="w", pady=(6,0))
        self.listbox = Listbox(self.frame, width=60, height=8)
        self.listbox.pack(pady=4, fill="x")
        self.listbox.bind("<<ListboxSelect>>", self.on_movie_select)

        Button(self.frame, text="Obnovit filmy", command=self.refresh_movies).pack(pady=4)

        #  Panel pro sedadla 
        self.seats_frame = Frame(self.frame)
        self.seats_frame.pack(pady=8, fill="both", expand=True)

        # mapovani indexu listbox -> Movie 
        self._movies_index = []

        self.refresh_movies()

    def add_theater(self):
        try:
            number = int(self.theater_number_entry.get())
            seats = int(self.seat_count_entry.get())
            self.cinema.add_theater(number, seats)
            messagebox.showinfo("OK", f"Sal {number} přidan s {seats} misty.")
            self.theater_number_entry.delete(0, END)
            self.seat_count_entry.delete(0, END)
        except ValueError as e:
            messagebox.showerror("Chyba", f"Neplatný vstup nebo chyba: {e}")

    def add_movie(self):
        try:
            name = self.movie_name_entry.get().strip()
            dt_str = self.movie_dt_entry.get().strip()
            dt = datetime.strptime(dt_str, "%d:%m:%Y %H:%M")
            theater = int(self.movie_theater_entry.get().strip())
            self.cinema.add_movie(name, dt, theater)
            messagebox.showinfo("OK", f"Film '{name}' přidan do salu {theater} v {dt_str}.")
            self.movie_name_entry.delete(0, END)
            self.movie_dt_entry.delete(0, END)
            self.movie_theater_entry.delete(0, END)
            self.refresh_movies()
        except ValueError as e:
            messagebox.showerror("Chyba", f"Neplatný vstup nebo chyba: {e}")

    def refresh_movies(self):
        self.listbox.delete(0, END)
        self._movies_index = []
        for m in self.cinema.get_all_movies():
            label = f"{m.name} | {m.dt.strftime('%d:%m:%Y %H:%M')} | sal {m.theater_number}"
            self.listbox.insert(END, label)
            self._movies_index.append(m)
        for widget in self.seats_frame.winfo_children():
            widget.destroy()

    def on_movie_select(self, event):
        selection = self.listbox.curselection()
        if not selection:
            return
        idx = selection[0]
        movie = self._movies_index[idx]
        # vykreslime sedadla pro tento film
        self.show_seats_for_movie(movie)

    def show_seats_for_movie(self, movie):
        # vycistime panel
        for widget in self.seats_frame.winfo_children():
            widget.destroy()

        Label(self.seats_frame, text=f"{movie.name} | {movie.dt.strftime('%d:%m:%Y %H:%M')} | sal {movie.theater_number}", font=("Arial", 12, "bold")).pack(pady=(0,6))

        # Zjistime rozlozeni: sloupce = DEFAULT_COLUMNS, řadky dle seat_count
        seat_count = len(movie.seats)
        cols = DEFAULT_COLUMNS
        rows = (seat_count + cols - 1) // cols

        grid_frame = Frame(self.seats_frame)
        grid_frame.pack()

        # vytvořime tlacitka a mapujeme cislo sedadla -> tlacitko
        self._seat_buttons = {}

        for i in range(seat_count):
            seat_number = i + 1
            r = i // cols
            c = i % cols
            btn = Button(grid_frame, text=str(seat_number), width=4, height=2,
                         command=lambda sn=seat_number, mv=movie: self.on_seat_click(mv, sn))
            # nastaveni barvy/stavu podle obsazenosti
            if movie.is_seat_booked(seat_number):
                btn.config(state=DISABLED, relief=SUNKEN, bg="salmon")
            else:
                btn.config(bg="lightgreen")
            btn.grid(row=r, column=c, padx=3, pady=3)
            self._seat_buttons[seat_number] = btn

        # info a tlacitka pod mřizkou
        info_frame = Frame(self.seats_frame)
        info_frame.pack(pady=(8,0), fill="x")
        free = movie.free_seats()
        Label(info_frame, text=f"Volna mista: {len(free)} / {seat_count}").pack(side="left")
        Button(info_frame, text="Obnovit zobrazeni", command=self.refresh_movies).pack(side="right")

    def on_seat_click(self, movie, seat_number):
        try:
            success = self.cinema.book_seat(movie.dt, movie.theater_number, seat_number)
            if success:
                messagebox.showinfo("Rezervace", f"Sedadlo {seat_number} uspesne rezervovano.")
                # aktualizuj tlacitko
                btn = self._seat_buttons.get(seat_number)
                if btn:
                    btn.config(state=DISABLED, relief=SUNKEN, bg="salmon")
            else:
                messagebox.showwarning("Rezervace", f"Sedadlo {seat_number} je jiz obsazene nebo neplatne.")
                # znovu aktualizujeme stav tlacitka
                btn = self._seat_buttons.get(seat_number)
                if btn:
                    btn.config(state=DISABLED, relief=SUNKEN, bg="salmon")
        except Exception as e:
            messagebox.showerror("Chyba", str(e))
