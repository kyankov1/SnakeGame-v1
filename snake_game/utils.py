import pygame
from snake_game.settings import SNAKE_COLOR, GREEN, MAP_COLOR, BACKGROUND_COLOR, APPLE_COLOR, WIDTH, HEIGHT,APP_WIDTH, APP_HEIGHT

def draw_pause_menu(WIN):
    font = pygame.font.SysFont(None, 72)
    text = font.render("PAUSED", True, (255, 255, 255))
    WIN.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - text.get_height()//2))

def draw_game_over_menu(WIN):
    WIN = pygame.display.get_surface()
    font = pygame.font.SysFont(None, 72)
    text = font.render("GAME OVER", True, (255, 0, 0))
    WIN.blit(text, (APP_WIDTH//2 - text.get_width()//2, APP_HEIGHT//2 - text.get_height()//2))
    font2 = pygame.font.SysFont(None, 32)
    text2 = font2.render("Press R to restart", True, (255, 255, 255))
    WIN.blit(text2, (APP_WIDTH//2 - text2.get_width()//2, APP_HEIGHT//2 + 50))

def draw_score(WIN, score):
    font = pygame.font.SysFont(None, 24)
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    WIN.blit(text, (10, APP_HEIGHT-20))

def draw_speed(WIN, speed):
    font = pygame.font.SysFont(None, 24)
    text = font.render(f"Speed: {int(speed)}", True, (255,255,255))
    WIN.blit(text, (APP_WIDTH - 100, APP_HEIGHT-20))

def draw_window(map, snake, apple, paused, game_over, score, speed):
    WIN = pygame.display.get_surface()
    WIN.fill(BACKGROUND_COLOR)

    pygame.draw.rect(WIN, MAP_COLOR, map)
    pygame.draw.rect(WIN, APPLE_COLOR, apple)
    pygame.draw.rect(WIN, SNAKE_COLOR, snake[0])

    for segment in snake[1:]:
        pygame.draw.rect(WIN, SNAKE_COLOR, segment)
    draw_score(WIN, score)
    draw_speed(WIN, speed)
    if game_over:
        draw_game_over_menu(WIN)
    if paused:
        draw_pause_menu(WIN)
    pygame.display.update()
