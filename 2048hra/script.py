import pygame
from animal import *
from dog import *
from cat import *
from game import *

SIZE = 4
CELL = 100
MARGIN = 5
WIDTH = HEIGHT = SIZE * CELL

EMPTY_COLOR = (30, 30, 30)
BG_COLOR = (20, 20, 20)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2048: Psi vs Kočky")

game = Game()
running = True
winner = None

image_cache = {}

def get_image(path):
    if path not in image_cache:
        img = pygame.image.load(path).convert_alpha()
        img = pygame.transform.smoothscale(img, (CELL - MARGIN*2, CELL - MARGIN*2))
        image_cache[path] = img
    return image_cache[path]

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and not winner:
            if event.key == pygame.K_UP:
                game.move(-1, 0)
            elif event.key == pygame.K_DOWN:
                game.move(1, 0)
            elif event.key == pygame.K_LEFT:
                game.move(0, -1)
            elif event.key == pygame.K_RIGHT:
                game.move(0, 1)
            winner = game.check_win()

    screen.fill(BG_COLOR)

    for r in range(SIZE):
        for c in range(SIZE):
            rect = pygame.Rect(
                c * CELL + MARGIN,
                r * CELL + MARGIN,
                CELL - MARGIN * 2,
                CELL - MARGIN * 2
            )

            a = game.board[r][c]

            if not a:
                pygame.draw.rect(screen, EMPTY_COLOR, rect)
            else:
                pygame.draw.rect(screen, EMPTY_COLOR, rect)
                img = get_image(a.image)
                screen.blit(img, rect.topleft)

    if winner:
        font = pygame.font.SysFont(None, 48)
        overlay = font.render(winner, True, (255, 255, 0))
        screen.blit(overlay, (WIDTH//2 - overlay.get_width()//2, HEIGHT//2))

    pygame.display.flip()

pygame.quit()
