from abc import ABC, abstractmethod
from vector2d import Vector2D
from collision_info import CollisionInfo

class Collider(ABC):
    def __init__(self, position: Vector2D):
        self.position = position

    @abstractmethod
    def collide(self, other: 'Collider'):
        pass

    @abstractmethod
    def collide_with_circle(self, other: 'Collider'):
        pass

    @abstractmethod
    def collide_with_rect(self, other: 'Collider'):
        pass

    @classmethod
    def circle_collision(cls, circle1: 'CircleCollider', circle2: 'CircleCollider'):
        square_distance = (circle1.position - circle2.position).square_size()
        square_radius = (circle1.radius + circle2.radius) ** 2
        if square_distance < square_radius:
            pen = (circle1.radius + circle2.radius) - square_distance ** 0.5
            norm = (circle1.position - circle2.position).unit()
            return CollisionInfo(norm, pen * norm)

    @classmethod
    def circle_rect_collision(cls, circle: 'CircleCollider', rect: 'RectCollider'):
        center = circle.position
        close_point = Vector2D(center.x, center.y)
        left = rect.position.x
        right = rect.position.x + rect.width
        top = rect.position.y
        bottom = rect.position.y + rect.height

        if close_point.x > right:
            close_point.x = right
        if close_point.x < left:
            close_point.x = left
        if close_point.y > bottom:
            close_point.y = bottom
        if close_point.y < top:
            close_point.y = top

        if (close_point - center).square_size() < circle.radius ** 2:
            norm = (close_point - center).unit()
            circle_point = norm * circle.radius + center
            return CollisionInfo(norm, circle_point - close_point)
        
    
    @classmethod
    def rect_collision(cls, rect1: 'RectCollider', rect2: 'RectCollider'):
        if (rect1.position.x < rect2.position.x + rect2.width 
            and rect1.position.x + rect1.width > rect2.position.x
            and rect1.position.y < rect2.position.y + rect2.height 
            and rect1.position.y + rect1.height > rect2.position.y):
            
            left = rect2.position.x - (rect1.position.x + rect1.width)
            right = rect1.position.x - (rect2.position.x + rect2.width)
            top = rect2.position.y - (rect1.position.y + rect1.height)
            bottom = rect1.position.y - (rect2.position.y + rect2.height)

            pen_x = min(abs(left), abs(right))
            pen_y = min(abs(top), abs(bottom))

            if pen_x < pen_y:
                if abs(left) < abs(right):
                    return CollisionInfo(Vector2D(-1, 0), Vector2D(-pen_x, 0))
                else:
                    return CollisionInfo(Vector2D(1, 0), Vector2D(pen_x, 0))
            else:
                if abs(top) < abs(bottom):
                    return CollisionInfo(Vector2D(0, -1), Vector2D(0, -pen_y))
                else:
                    return CollisionInfo(Vector2D(0, 1), Vector2D(0, pen_y))


class CircleCollider(Collider):
    def __init__(self, position: Vector2D, radius: float):
        super().__init__(position)
        self.radius = radius

    def collide(self, other: Collider):
        return other.collide_with_circle(self)

    def collide_with_circle(self, other):
        return self.circle_collision(self, other)

    def collide_with_rect(self, other):
        res = (self.circle_rect_collision(self, other))
        if res is not None:
            return -(res)

class RectCollider(Collider):
    def __init__(self, position: Vector2D, width: float, height: float):
        super().__init__(position)
        self.width = width
        self.height = height
    
    def center(self):
        return Vector2D(self.position.x + self.width/2, self.position.y + self.height/2)
    
    def collide(self, other: Collider):
        return other.collide_with_rect(self)

    def collide_with_circle(self, other):
        return self.circle_rect_collision(other, self)

    def collide_with_rect(self, other):
        return self.rect_collision(self, other)

