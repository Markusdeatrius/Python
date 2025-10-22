# 1.List
def remove_duplictes(seq):
    seen = set()
    result = []
    for item in seq:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result
numbers = [3, 5, 6, 7, 8, 9, 8, 9, 3]
print(remove_duplictes(numbers))
#2.Tuple
osoba = 'Marek', 'Vyletal', '18'

jmeno, prijmeni, vek = osoba

print(f"Jmenuji se {jmeno} {prijmeni} a je mi {vek} let")

#3.Set

A = {"jablko", "banán", "hruška"}
B = {"banán", "pomeranč", "hruška"}

spolecne = A & B
print("Prvky v obou množinách:", spolecne)

jenA = A - B
print("Prvky jen v první množině:", jenA)

sjednoceni = A | B
print("Prvky v obou množinách (bez duplicit):", sjednoceni)

jenPrvni = A ^ B
print("Prvky jen v jedné množině:", jenPrvni)