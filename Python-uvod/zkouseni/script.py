import math
 
def min(a, b):
    if a < b:
        return a
    return b
def max(a, b):
    if a > b:
        return a
    return b
 
a = input("zadej prvni cislo: ")
b = input("zadej druhe cislo: ")
c = input("zadej treti cislo: ")
d = input("zadej ctvrte cislo: ")
e = input("zadej pate cislo: ")
 
 
print(max(a, max(b, max(c, max(d, e)))))