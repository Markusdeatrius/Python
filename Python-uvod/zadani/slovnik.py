from tridy import Person

persons = {}

while True:
    print("Co chces delat, muzes: Pridat | Odebrat a Vyhledat")

    volba = input("Zadej volbu: ")


    if volba == "Pridat":
        jmeno = input("Zadej jméno: ")
        vek = int(input("Zadej věk: "))
        prijmeni = input("Zadej příjmení: ")

        persons[jmeno] = {"vek": vek, "prijmeni": prijmeni}
    elif volba == "Vyhledat":
        vyhledavana_osoba = input("Zadejte jmeno hledane osoby: ")
        if vyhledavana_osoba in persons:
            osoba = persons[jmeno]
            print(f"Nalezeno: {jmeno}: věk {osoba['vek']}, příjmení {osoba['prijmeni']}")
        else:
            print(f"Neni v seznamu.")
    elif volba == "Odebrat":
        odebirana_osoba = input("Zadej jmeno toho koho chces odebrat: ")
        if odebirana_osoba in persons:
            osoba = persons.pop(odebirana_osoba)
            print("Osoba byla odebrana")
        else:
            print("Neexistuje")
