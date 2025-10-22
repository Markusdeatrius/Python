from animal import *
class Cat(Animal):
    def __init__(self):
        super().__init__('Cat', 9)
        self.attack_list['scratch'] = Attack(2, 0.7)
        self.attack_list['bite'] = Attack(3, 0.5)