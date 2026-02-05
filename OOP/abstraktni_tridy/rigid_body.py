from shapes import *
class RigidBody():
    def __init__(self, shape: Shape, velocity: Vector2D):
        self.shape = shape
        self.velocity = velocity

    @property
    def mass(self):
        return self.shape.area

    @property
    def position(self):
        return self.shape.position
    
    @position.setter
    def position(self, value):
        self.shape.position = value

    def update(self):
        self.shape.position += self.velocity

    def __get_collider(self, collison_object):
        if isinstance(collison_object, RigidBody):
            return collison_object.shape.collider
        elif isinstance(collison_object, Shape):
            return collison_object.collider
        else:
            return collison_object

    def collide(self, collider: Collider):
        collider = self.__get_collider(collider)
        return self.shape.collider.collide(collider)


