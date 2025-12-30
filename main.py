import pygame
import os

from snake_game.game import Game
from snake_game.settings import WIDTH, HEIGHT, APP_WIDTH, APP_HEIGHT, FPS, FPS_CAP, STEP, BACKGROUND_COLOR
from snake_game.menu import start_menu

pygame.init()
pygame.mixer.init()
WIN = pygame.display.set_mode((APP_WIDTH, APP_HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("Snake")

GAME_SURFACE = pygame.Surface((WIDTH, HEIGHT))

BASE_DIR = os.path.dirname(__file__)
ASSETS_DIR = os.path.join(BASE_DIR, "snake_assets")
FONT_DIR = os.path.join(ASSETS_DIR, "fonts", "Pixeboy.ttf")
IMAGES_DIR = os.path.join(ASSETS_DIR, "images 40x40")
SOUNDS_DIR = os.path.join(ASSETS_DIR, "sounds")

APPLE_IMG  = pygame.image.load(os.path.join(IMAGES_DIR, "apple.png")).convert_alpha()
GHOST_IMG  = pygame.image.load(os.path.join(IMAGES_DIR, "ghost.png")).convert_alpha()
SHRINK_IMG = pygame.image.load(os.path.join(IMAGES_DIR, "shrink.png")).convert_alpha()
SLOW_IMG   = pygame.image.load(os.path.join(IMAGES_DIR, "slowdown.png")).convert_alpha()
SPEED_IMG  = pygame.image.load(os.path.join(IMAGES_DIR, "speedup.png")).convert_alpha()
HEAD_IMG   = pygame.image.load(os.path.join(IMAGES_DIR, "head.png")).convert_alpha()
OPEN_IMG   = pygame.image.load(os.path.join(IMAGES_DIR, "head_open.png")).convert_alpha()
DEAD_IMG   = pygame.image.load(os.path.join(IMAGES_DIR, "head_dead.png")).convert_alpha()
TONGUE_IMG = pygame.image.load(os.path.join(IMAGES_DIR, "tongue.png")).convert_alpha()

BACK_SOUND = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "background.wav"))
EAT_SOUND = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "apple_eat.wav"))
BONUS_SHOW_SOUND = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "bonus_show.wav"))
BONUS_HIDE_SOUND = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "bonus_hide.wav"))
DIR_SOUND = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "change_dir.wav"))
DEAD_SOUND = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "dead.wav"))
GHOST_SOUND = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "ghost.wav"))
SHRINK_SOUND = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "shrink.wav"))
SLOW_SOUND = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "slowdown.wav"))
SPEED_SOUND = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "speedup.wav"))

def main():
    #engine()

    player_name = start_menu(WIN)
    game = Game(WIN, GAME_SURFACE)
    game.play(player_name)

    pygame.quit()

if __name__ == "__main__":
    main()