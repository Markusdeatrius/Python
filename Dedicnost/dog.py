from animal import *
class Dog(Animal):
    def __init__(self):
        super().__init__('Dog', 10)
        self.attack_list['scratch'] = Attack(3, 0.7)
        self.attack_list['bite'] = Attack(4, 0.5)
    
    
    
