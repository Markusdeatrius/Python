from attack import *
from random import *

class Animal:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
        self.attack_list = {}
    
    def __str__(self):
        return f'|{self.name} HP : {self.hp}; Attacks : {self.attack_list}|'
    
    def __repr__(self):
        return str(self)
    
    def attack(self, type):
        if type in self.attack_list:
            return self.attack_list[type]
        else:
            return
        
    def take_damage(self, attack: Attack):
        rng = random()
        if rng < attack.chance:
            self.hp -= attack.power
            print(f'{self.name} took {attack.power} damage.')
            return True
        else:
            print(f'{self.name} dodged the attack.')
            return False

    @property    
    def is_alive(self):
        return self.hp > 0