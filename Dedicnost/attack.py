class Attack:
    def __init__(self, power, chance):
        self.power = power
        self.chance = chance

    def __str__(self):
        return f'(Power : {self.power}, Chance : {self.chance})'

    def __repr__(self):
        return str(self)