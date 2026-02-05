from abc import abstractmethod


class Animal():
    def __init__(self, level):
        self.level = level

    @property
    @abstractmethod
    def faction(self):
        pass

    def __add__(self, other):
        if other and self.faction == other.faction and self.level == other.level:
            if self.level < 3:
                return type(self)(self.level + 1)
        return None

    def __sub__(self, other):
        if self.faction == other.faction:
            return None
        if self.level > other.level:
            return self
        elif self.level < other.level:
            return other

        return None
