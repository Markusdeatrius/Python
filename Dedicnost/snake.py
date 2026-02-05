from animal import *


class Snake(Animal):
    def __init__(self):
        super().__init__('Snake', 6)
        self.attack_list['bite'] = Attack(4, 0.8)
        self.attack_list['venomous bite'] = Attack(8, 0.5)



