from animal import *

class Dog(Animal):
    images = {
        1: "obrazky/puppy.png",
        2: "obrazky/dog.png",
        3: "obrazky/wolf.png"
    }

    @property
    def faction(self):
        return "dog"

    @property
    def image(self):
        return self.images[self.level]
