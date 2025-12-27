import pygame
from snake_game.settings import WIDTH, HEIGHT, APP_WIDTH,APP_HEIGHT, FPS, FPS_CAP
from snake_game.snake import enqueue_direction, apply_next_direction, move_snake, create_new_snake, direction_queue
from snake_game.fruits import random_apple_position
from snake_game.utils import draw_window
from snake_game.menu import start_menu
from snake_game.highscore import save_highscore

pygame.init()
WIN = pygame.display.set_mode((APP_WIDTH, APP_HEIGHT))
pygame.display.set_caption("Snake")

def engine():
    player_name = start_menu(WIN)
    map = pygame.Rect(0, 0, WIDTH, HEIGHT)
    snake = create_new_snake(WIDTH, HEIGHT)
    apple = random_apple_position(snake, WIDTH, HEIGHT)

    score = 0
    speed = FPS
    clock = pygame.time.Clock()

    run = True
    paused = False
    game_over = False

    while run:
        clock.tick(speed)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                run = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE and not game_over:
                    direction_queue.clear()
                    paused = not paused

                elif event.key == pygame.K_r:
                    direction_queue.clear()
                    snake = create_new_snake(WIDTH, HEIGHT)
                    apple = random_apple_position(snake, WIDTH, HEIGHT)
                    score = 0
                    speed = FPS
                    paused = False
                    game_over = False

                elif not paused and not game_over:
                    enqueue_direction(event)

        if not paused and not game_over:
            apply_next_direction()
            grow = snake[0].colliderect(apple)
            if grow:
                apple = random_apple_position(snake, WIDTH, HEIGHT)
                score += 1
                if speed < FPS_CAP:
                    speed = FPS + score // 10
            
            moved = move_snake(snake, WIDTH, HEIGHT, grow)
            if not moved:
                game_over = True
                save_highscore(player_name, score)

        draw_window(map, snake, apple, paused, game_over, score, speed)

    pygame.quit()
