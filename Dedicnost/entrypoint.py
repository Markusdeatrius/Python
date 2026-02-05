from cat import *
from dog import *
from snake import *
from random import *

animals = {
    'cat': Cat(),
    'dog': Dog(),
    'snake': Snake()
}

while True:
    animal_key = input(f"Choose your animal: {list(animals.keys())}  :  ")

    if animal_key in animals:
        chosen_animal = animals.pop(animal_key)
        break
    else:
        print("Invalid animal. Try again.")


opponent_key = list(animals.keys())[randint(0, len(animals) - 1)]
opponent = animals[opponent_key]

print(f"Your animal is a {chosen_animal.name}")
print(f"Your opponent is a {opponent.name}")


while chosen_animal.is_alive and opponent.is_alive:
    print("\nAvailable attacks:")
    for attack in chosen_animal.attack_list:
        print(f"- {attack}")

    attack_key = input("Choose your attack: ")

    if attack_key not in chosen_animal.attack_list:
        print("Unknown attack, try again.")
        continue


    attack = chosen_animal.attack(attack_key)
    if opponent.take_damage(attack):
        print(f"{opponent.name} took {attack.power} damage! ({opponent.hp} HP left)")
    else:
        print(f"{opponent.name} dodged the attack!")


    if not opponent.is_alive:
        print(f"\n{opponent.name} is defeated! You win!")
        break

    opponent_attack_key = choice(list(opponent.attack_list.keys()))
    opponent_attack = opponent.attack(opponent_attack_key)
    print(f"\n{opponent.name} attacks back with {opponent_attack_key}!")

    if chosen_animal.take_damage(opponent_attack):
        print(f"{chosen_animal.name} took {attack.power} damage! ({chosen_animal.hp} HP left)")
    else:
        print(f"{chosen_animal.name} dodged the attack!")

    if not chosen_animal.is_alive:
        print(f"\n{chosen_animal.name} is defeated! You lose!")
        break
