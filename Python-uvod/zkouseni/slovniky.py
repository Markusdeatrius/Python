osoby = {
    "Jan": 26,
    "Jana": 10,
    "Albert": 87,
    "Alice": 68
}

vek = osoby.setdefault("Michal", 43)
print(osoby)

vek = osoby.pop('Michal')
print(osoby)
