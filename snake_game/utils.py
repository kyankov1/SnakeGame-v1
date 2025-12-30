import pygame
from snake_game.settings import SNAKE_COLOR, SNAKE_COLOR,SNAKE_COLOR2, BACKGROUND_COLOR, APPLE_COLOR, WIDTH, HEIGHT,APP_WIDTH, APP_HEIGHT

def draw_out_of_focus(window):
    overlay = pygame.Surface(window.get_size(), pygame.SRCALPHA)  # SRCALPHA за прозрачност
    overlay.fill((0, 0, 0, 50))  # RGB + Alpha (0=прозрачно, 255=непрозрачно)
    window.blit(overlay, (0, 0))

def draw_pause_menu(WIN):
    APP_WIDTH, APP_HEIGHT = WIN.get_size()
    from main import FONT_DIR
    font = pygame.font.Font(FONT_DIR, 72)
    text = font.render("PAUSED", True, (255, 255, 255))
    WIN.blit(text, (APP_WIDTH//2 - text.get_width()//2, APP_HEIGHT//2 - text.get_height()//2))

def draw_game_over_menu(WIN):
    APP_WIDTH, APP_HEIGHT = WIN.get_size()
    from main import FONT_DIR
    font = pygame.font.Font(FONT_DIR, 72)
    text = font.render("GAME OVER", True, (255, 0, 0))
    WIN.blit(text, (APP_WIDTH//2 - text.get_width()//2, APP_HEIGHT//2 - text.get_height()//2))
    font2 = pygame.font.Font(FONT_DIR, 32)
    text2 = font2.render("Press R to restart", True, (255, 255, 255))
    WIN.blit(text2, (APP_WIDTH//2 - text2.get_width()//2, APP_HEIGHT//2 + 50))

def draw_score(WIN, score):
    APP_WIDTH, APP_HEIGHT = WIN.get_size()
    from main import FONT_DIR
    font = pygame.font.Font(FONT_DIR, 24)
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    WIN.blit(text, (10, APP_HEIGHT-20))

def draw_speed(WIN, speed):
    APP_WIDTH, APP_HEIGHT = WIN.get_size()
    from main import FONT_DIR
    font = pygame.font.Font(FONT_DIR, 24)
    text = font.render(f"Speed: {int(speed)}", True, (255,255,255))
    WIN.blit(text, (APP_WIDTH - 100, APP_HEIGHT-20))


def draw_window(window, surface, game, map, snake, apple, bonus, paused, game_over, score, speed):

    # --- 1. Рисуваме играта върху GAME_SURFACE ---
    surface.fill(BACKGROUND_COLOR)

    map.draw(surface)
    snake.draw(apple, surface)
    apple.draw(surface)
    bonus.draw(surface)

    if paused:
        draw_out_of_focus(surface)
        draw_pause_menu(surface)

    if game_over:
        draw_out_of_focus(surface)
        draw_game_over_menu(surface)

    

    # --- 2. Скалираме към прозореца ---
    window_w, window_h = window.get_size()

    scale = min(window_w / APP_WIDTH, window_h / APP_HEIGHT)
    scaled_w = int(WIDTH * scale)
    scaled_h = int(HEIGHT * scale)

    scaled_surface = pygame.transform.scale(surface, (scaled_w, scaled_h))

    offset_x = (window_w - scaled_w) // 2
    offset_y = (window_h - scaled_h) // 2

    window.fill((0, 0, 0))
    window.blit(scaled_surface, (offset_x, offset_y))

    # --- 3. UI / Menus (НЕ се скалират) ---
    draw_score(window, score)
    draw_speed(window, speed)
    bonus.draw_effect_ui(game, x=window_w // 2 - 70, y = 20)


    pygame.display.update()


