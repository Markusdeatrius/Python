from shapes import *
from vector2d import Vector2D as V2D
from colliders import *
import pygame
from rigid_body import *
from scene import *
import random
pygame.init()


screen = pygame.display.set_mode((700, 700))
scene = Scene(screen)

running = True
scene.add(
    RigidBody(
        Rectangle(V2D(200, 250), 100, 100, (255, 0, 0)),
        V2D(0, -1)
    )
).add(
    RigidBody(
        Circle(V2D(250, 150), 50),
        V2D(0,1)
    )
)

def random_shape():
    if random.random() > 0.5:
        scene.add(RigidBody(Circle(V2D(random.random() * 700, random.random() * 700), random.random() * 50 + 20, random_color()), V2D(random.random() * 3, random.random() * 3)))
    else:
        scene.add(RigidBody(Rectangle(V2D(random.random() * 700, random.random() * 700), random.random() * 100 + 20, random.random() * 100 + 20, random_color()), V2D(random.random() * 3, random.random() * 3)))

def random_color():
    return (random.random() * 255, random.random() * 255, random.random() * 255)

while running:
    pygame.time.Clock().tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            random_shape()
    scene.update()

