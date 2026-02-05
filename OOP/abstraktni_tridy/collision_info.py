from vector2d import Vector2D
class CollisionInfo:
    def __init__(self, normal: Vector2D, pen: Vector2D):
        self.normal = normal
        self.pen = pen
    
    def __neg__(self):
        return CollisionInfo(-self.normal, -self.pen)