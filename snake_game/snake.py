import pygame
from snake_game.settings import STEP, OPPOSITE, DEFAULT_FACING


direction_queue = []
MAX_QUEUE = 2

def enqueue_direction(event):
    global direction_queue
    if event.type != pygame.KEYDOWN:
        return
    if len(direction_queue) >= MAX_QUEUE:
        return

    if event.key in (pygame.K_w, pygame.K_UP):
        new = "NORTH"
    elif event.key in (pygame.K_a, pygame.K_LEFT):
        new = "WEST"
    elif event.key in (pygame.K_s, pygame.K_DOWN):
        new = "SOUTH"
    elif event.key in (pygame.K_d, pygame.K_RIGHT):
        new = "EAST"
    else:
        return

    if direction_queue and direction_queue[-1] == new:
        return

    direction_queue.append(new)

def apply_next_direction():
    global FACING
    if not direction_queue:
        return
    next_dir = direction_queue.pop(0)
    if OPPOSITE[FACING] != next_dir:
        FACING = next_dir

def get_new_head(head):
    x, y = head.x, head.y
    if FACING == "NORTH":
        y -= STEP
    elif FACING == "WEST":
        x -= STEP
    elif FACING == "SOUTH":
        y += STEP
    elif FACING == "EAST":
        x += STEP
    return pygame.Rect(x, y, STEP, STEP)

def move_snake(snake, width, height, grow=False):
    new_head = get_new_head(snake[0])
    if new_head.x < 0 or new_head.x >= width or new_head.y < 0 or new_head.y >= height:
        return False

    snake.insert(0, new_head)
    if not grow:
        snake.pop()
    
    if new_head.collidelist(snake[1:]) != -1:
        return False
    
    return True

def create_new_snake(width, height):
    start_x = width // 2
    start_y = height // 2
    snake = [
        pygame.Rect(start_x, start_y, STEP, STEP),
        pygame.Rect(start_x - STEP, start_y, STEP, STEP),
        pygame.Rect(start_x - 2*STEP, start_y, STEP, STEP),
    ]
    global FACING, direction_queue
    FACING = DEFAULT_FACING
    direction_queue = []
    return snake
