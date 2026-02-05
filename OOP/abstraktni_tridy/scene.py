from pygame import *
from rigid_body import *
from vector2d import Vector2D as V2D
from colliders import *
import random

MIN_SIZE = 4
SPLIT_RATIO = 0.5
IMPACT_THRESHOLD = 5


class Scene:

    def __init__(self, screen: Surface):
        self.screen = screen
        self.rigid_bodies = []
        self.gravity = V2D(0, 0.4)

        self.left_boundary = RectCollider(Vector2D(-100, 0), 100, screen.get_height())
        self.right_boundary = RectCollider(Vector2D(screen.get_width(), 0), 100, screen.get_height())
        self.top_boundary = RectCollider(Vector2D(0, -100), screen.get_width(), 100)
        self.bottom_boundary = RectCollider(Vector2D(0, screen.get_height()), screen.get_width(), 100)

    def add(self, rigid_body: RigidBody):
        self.rigid_bodies.append(rigid_body)
        return self

    def resolve_penetration(self, body1, body2, col_info):
        n = col_info.normal.unit()
        pen = col_info.pen

        m1 = body1.mass
        m2 = body2.mass

        inv_m1 = 0 if m1 == 0 else 1 / m1
        inv_m2 = 0 if m2 == 0 else 1 / m2
        inv_sum = inv_m1 + inv_m2
        if inv_sum == 0:
            return

        body1.position -= n * pen * (inv_m1 / inv_sum)
        body2.position += n * pen * (inv_m2 / inv_sum)

    def elastic_collision_with_normal(self, body1, body2, col_info):
        n = col_info.normal.unit()

        rv = body2.velocity - body1.velocity
        vel_along_normal = rv.dot(n)

        if vel_along_normal > 0:
            return

        m1 = body1.mass
        m2 = body2.mass

        inv_m1 = 0 if m1 == 0 else 1 / m1
        inv_m2 = 0 if m2 == 0 else 1 / m2

        j = -(2 * vel_along_normal) / (inv_m1 + inv_m2)
        impulse = n * j

        body1.velocity -= impulse * inv_m1
        body2.velocity += impulse * inv_m2

    def collide_with_walls(self, b):
        col = b.collide(self.left_boundary)
        if col:
            b.position -= col.normal.unit() * col.pen
            if b.velocity.x < 0:
                b.velocity.x *= -1

        col = b.collide(self.right_boundary)
        if col:
            b.position -= col.normal.unit() * col.pen
            if b.velocity.x > 0:
                b.velocity.x *= -1

        col = b.collide(self.top_boundary)
        if col:
            b.position -= col.normal.unit() * col.pen
            if b.velocity.y < 0:
                b.velocity.y *= -1

        col = b.collide(self.bottom_boundary)
        if col:
            b.position -= col.normal.unit() * col.pen
            if b.velocity.y > 0:
                b.velocity.y *= -1

    def split_body(self, body):
        shape = body.shape
        pos = body.position

        if isinstance(shape, Circle):
            r = shape.radius * SPLIT_RATIO
            if r < MIN_SIZE:
                return []

            v1 = body.velocity + V2D(random.uniform(-1, 1), random.uniform(-1, 1))
            v2 = body.velocity + V2D(random.uniform(-1, 1), random.uniform(-1, 1))

            return [
                RigidBody(Circle(pos + V2D(r, 0), r, shape.color), v1),
                RigidBody(Circle(pos - V2D(r, 0), r, shape.color), v2),
            ]

        if isinstance(shape, Rectangle):
            w = shape.width * SPLIT_RATIO
            h = shape.height * SPLIT_RATIO
            if w < MIN_SIZE or h < MIN_SIZE:
                return []

            v1 = body.velocity + V2D(random.uniform(-1, 1), random.uniform(-1, 1))
            v2 = body.velocity + V2D(random.uniform(-1, 1), random.uniform(-1, 1))

            return [
                RigidBody(Rectangle(pos + V2D(w, 0), w, h, shape.color), v1),
                RigidBody(Rectangle(pos - V2D(w, 0), w, h, shape.color), v2),
            ]

        return []

    def update(self):
        for b in self.rigid_bodies:
            if b.mass != 0:
                b.velocity += self.gravity
            b.update()
            self.collide_with_walls(b)

        to_add = []
        to_remove = set()

        for i in range(len(self.rigid_bodies)):
            for j in range(i + 1, len(self.rigid_bodies)):
                b1 = self.rigid_bodies[i]
                b2 = self.rigid_bodies[j]

                if b1 in to_remove or b2 in to_remove:
                    continue

                col = b1.collide(b2)
                if col is None:
                    continue

                self.elastic_collision_with_normal(b1, b2, col)
                self.resolve_penetration(b1, b2, col)

                impact = abs((b2.velocity - b1.velocity).dot(col.normal.unit()))
                if impact > IMPACT_THRESHOLD:
                    to_remove.add(b1)
                    to_add += self.split_body(b1)

        for b in to_remove:
            if b in self.rigid_bodies:
                self.rigid_bodies.remove(b)

        self.rigid_bodies += to_add

        self.screen.fill((33, 33, 33))
        for b in self.rigid_bodies:
            b.shape.draw(self.screen)
        display.flip()
