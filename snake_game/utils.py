import pygame
from snake_game.settings import SNAKE_COLOR, SNAKE_COLOR,SNAKE_COLOR2, BACKGROUND_COLOR, APPLE_COLOR, WIDTH, HEIGHT,APP_WIDTH, APP_HEIGHT

def draw_out_of_focus(window, assets) -> None: #Затъмнен фон при пауза и край на играта
    overlay = pygame.Surface(window.get_size(), pygame.SRCALPHA)  # SRCALPHA за прозрачност
    overlay.fill((0, 0, 0, 50))  # RGB + Alpha (0=прозрачно, 255=непрозрачно)
    window.blit(overlay, (0, 0))

def draw_pause_menu(WIN, assets) -> None: #Пауза
    APP_WIDTH, APP_HEIGHT = WIN.get_size()
    font = pygame.font.Font(assets["FONT_DIR"], 72)
    text = font.render("PAUSED", True, (255, 255, 255))
    WIN.blit(text, (APP_WIDTH//2 - text.get_width()//2, APP_HEIGHT//2 - text.get_height()//2))

def draw_game_over_menu(WIN, assets) -> None: #Край на играта
    APP_WIDTH, APP_HEIGHT = WIN.get_size()
    font = pygame.font.Font(assets["FONT_DIR"], 72)
    text = font.render("GAME OVER", True, (255, 0, 0))
    WIN.blit(text, (APP_WIDTH//2 - text.get_width()//2, APP_HEIGHT//2 - text.get_height()//2))
    font2 = pygame.font.Font(assets["FONT_DIR"], 32)
    text2 = font2.render("Press R to restart", True, (255, 255, 255))
    WIN.blit(text2, (APP_WIDTH//2 - text2.get_width()//2, APP_HEIGHT//2 + 50))

def draw_win_menu(WIN, assets) -> None: #Спечелена игра
    APP_WIDTH, APP_HEIGHT = WIN.get_size()
    font = pygame.font.Font(assets["FONT_DIR"], 72)
    text = font.render("YOU WIN", True, (0, 255, 0))
    WIN.blit(text, (APP_WIDTH//2 - text.get_width()//2, APP_HEIGHT//2 - text.get_height()//2))
    font2 = pygame.font.Font(assets["FONT_DIR"], 32)
    text2 = font2.render("Press R to restart", True, (255, 255, 255))
    WIN.blit(text2, (APP_WIDTH//2 - text2.get_width()//2, APP_HEIGHT//2 + 50))

def draw_score(WIN, assets, score) -> None: #Точки
    APP_WIDTH, APP_HEIGHT = WIN.get_size()
    font = pygame.font.Font(assets["FONT_DIR"], 24)
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    WIN.blit(text, (10, APP_HEIGHT-20))

def draw_speed(WIN, assets, speed) -> None: #Скорост
    APP_WIDTH, APP_HEIGHT = WIN.get_size()
    font = pygame.font.Font(assets["FONT_DIR"], 24)
    text = font.render(f"Speed: {int(speed)}", True, (255,255,255))
    WIN.blit(text, (APP_WIDTH - 100, APP_HEIGHT-20))



