import math
 
#polomer = float(input("Zadej polomer valce: "))
#vyska = float(input("Zadej vysku valce: "))
 
def obsah_podstavy(polomer):
    return math.pi * polomer ** 2
 
def povrch_plaste(polomer, vyska):
    return 2 * math.pi * polomer * vyska
 
def povrch_valce(polomer, vyska):
    return 2 * obsah_podstavy(polomer) + povrch_plaste(polomer, vyska)
 
 
def faktorial(hodnota):
    vysledek = 1
    for i in range(1, hodnota + 1):
        vysledek *= 1
    return vysledek
 
print(faktorial(5))
 
#print(f"Povrch válce je: {povrch_valce(polomer, vyska)}")
 
 
 
#napln "cisla" 10 cisly z inputu pomoci cyklu
cisla = []
 
for i in range(0, 10):
    cisla.append(float(input(f"zadej {i + 1} cislo: ")))
print(cisla)
 
prumer = 0
 
for hodnota in cisla:
    prumer += hodnota
prumer /= len(cisla)
 
soucet_sudych_pozic = 0
#                   start:stop:step
for hodnota in cisla[4   :  :-2]:
    soucet_sudych_pozic += hodnota
 
print(f"prumer hodnot je {prumer}")
print(f"soucet cisel na sudych pozicich{soucet_sudych_pozic}")
 

slova = []
 
for i in range(0, 3):
    slova.append(input(f"zadej {i + 1}. slovo: "))
slova.sort(key=lambda slovo: len(slovo))
print(slova)


mnozina = {1,2,3}
mnozina2 = {2,3,4}

prunik = mnozina & mnozina2
sjednoceni = mnozina | mnnozina2
rozdil = mnozina - mnozina2
sjednoceni_rozdilu = mnozina ^ mnozina2

print(mnozina)