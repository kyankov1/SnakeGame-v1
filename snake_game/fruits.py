import pygame
import random
from snake_game.settings import STEP

def random_apple_position(snake, width, height):
    while True:
        x = random.randrange(0, width, STEP)
        y = random.randrange(0, height, STEP)
        apple = pygame.Rect(x, y, STEP, STEP)
        if apple.collidelist(snake) == -1:
            return apple
