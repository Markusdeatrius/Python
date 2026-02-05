class Vector2D:

    @classmethod
    def __to_vector2d(cls, other):
        if isinstance(other, Vector2D):
           return other
        return Vector2D(other, other)
    
    def __neg__(self):
        return Vector2D(-self.x, -self.y)
    
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        other = Vector2D.__to_vector2d(other)
        return Vector2D(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        other = Vector2D.__to_vector2d(other)
        return Vector2D(self.x - other.x, self.y - other.y)

    def __rsub__(self, other):
        other = Vector2D.__to_vector2d(other)
        return Vector2D(other.x - self.x, other.y - self.y)
    
    def __mul__(self, other):
        other = Vector2D.__to_vector2d(other)
        return Vector2D(self.x * other.x, self.y * other.y)
    
    def __rmul__(self, other):
        other = Vector2D.__to_vector2d(other)
        return Vector2D(self.x * other.x, self.y * other.y)
    
    def __truediv__(self, other):
        other = Vector2D.__to_vector2d(other)
        if (other.x != 0 and other.y != 0):
            return Vector2D(self.x / other.x, self.y / other.y)
        return Vector2D(0, 0)
    
    def __rtruediv__(self, other):
        other = Vector2D.__to_vector2d(other)
        if self.x != 0 and self.y != 0:
            return Vector2D(other.x / self.x, other.y / self.y)
        return Vector2D(0, 0)
    
    def size(self):
        return (self.x ** 2 + self.y ** 2) ** (1/2)
    
    def square_size(self):
        return self.x ** 2 + self.y ** 2
    
    def unit(self):
        size = self.size()
        if size > 0:
            return self / size
        return Vector2D(1,0)
    
    def dot(self, other):
        return self.x * other.x + self.y * other.y
    
    def reflect(self, other):
        unit = other.unit()
        return self - 2 * self.dot(unit) * unit