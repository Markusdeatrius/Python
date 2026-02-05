from animal import *

class Cat(Animal):
    images = {
        1: "obrazky/kitten.png",
        2: "obrazky/cat.png",
        3: "obrazky/lion.png"
    }

    @property
    def faction(self):
        return "cat"

    @property
    def image(self):
        return self.images[self.level]
