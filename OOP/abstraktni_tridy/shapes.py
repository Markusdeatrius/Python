from abc import ABC, abstractmethod
from vector2d import Vector2D
from colliders import *
from math import pi
import pygame
class Shape(ABC):
    def __init__(self, collider: Collider, color: tuple = (255, 255, 255)):
        self.collider = collider
        self.color = color

    def collide(self, other: 'Shape'):
        return self.collider.collide(other.collider)
    
    @property
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def draw(self, screen: pygame.Surface):
        pass

    @property
    def position(self):
        return self.collider.position
    
    @position.setter
    def position(self, value: Vector2D):
        self.collider.position = value

class Rectangle(Shape):
    def __init__(self, position: Vector2D, width: float, height: float, color: tuple = (255, 255, 255)):
        super().__init__(RectCollider(position, width, height), color)

    def __draw_area(self):
        return (self.position.x, self.position.y, self.collider.width, self.collider.height)

    @property
    def width(self):
        return self.collider.width
    
    @property
    def height(self):
        return self.collider.height
    
    @property
    def area(self):
        return self.width * self.height

    def draw(self, screen: pygame.Surface):
        pygame.draw.rect(screen, self.color, self.__draw_area())

class Circle(Shape):
    def __init__(self, position: Vector2D, radius: float, color: tuple = (255, 255, 255)):
        super().__init__(CircleCollider(position, radius), color)

    def __draw_position(self):
        return (self.position.x, self.position.y)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, self.color, self.__draw_position(), self.radius)
    
    @property
    def area(self):
        return self.radius ** 2 * pi

    @property
    def radius(self):
        return self.collider.radius
    
    @radius.setter
    def radius(self, value: float):
        self.collider.radius = value