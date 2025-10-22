class Person:
    def __init__(self, jmeno, vek, prijmeni):
        self.jmeno = jmeno
        self.vek = vek
        self.prijmeni = prijmeni

    def __str__(self):
        return f"Jmeno: {self.jmeno}, Vek: {self.vek}, Prijmeni: {self.prijmeni},"


person = Person("Martin", "27", "Votypka")
print(person)
