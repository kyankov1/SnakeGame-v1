import pygame
import os


def resource_path(relative_path):
    import sys
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


def load_assets():
    assets = {}

    ASSETS_DIR = resource_path("snake_assets")
    IMAGES_DIR = os.path.join(ASSETS_DIR, "images 40x40")
    SOUNDS_DIR = os.path.join(ASSETS_DIR, "sounds")
    FONTS_DIR  = os.path.join(ASSETS_DIR, "fonts")

    # --- IMAGES ---
    assets["APPLE_IMG"]  = pygame.image.load(os.path.join(IMAGES_DIR, "apple.png")).convert_alpha()
    assets["GHOST_IMG"]  = pygame.image.load(os.path.join(IMAGES_DIR, "ghost.png")).convert_alpha()
    assets["SHRINK_IMG"] = pygame.image.load(os.path.join(IMAGES_DIR, "shrink.png")).convert_alpha()
    assets["SLOW_IMG"]   = pygame.image.load(os.path.join(IMAGES_DIR, "slowdown.png")).convert_alpha()
    assets["SPEED_IMG"]  = pygame.image.load(os.path.join(IMAGES_DIR, "speedup.png")).convert_alpha()
    assets["HEAD_IMG"]   = pygame.image.load(os.path.join(IMAGES_DIR, "head.png")).convert_alpha()
    assets["OPEN_IMG"]   = pygame.image.load(os.path.join(IMAGES_DIR, "head_open.png")).convert_alpha()
    assets["DEAD_IMG"]   = pygame.image.load(os.path.join(IMAGES_DIR, "head_dead.png")).convert_alpha()
    assets["TONGUE_IMG"] = pygame.image.load(os.path.join(IMAGES_DIR, "tongue.png")).convert_alpha()

    # --- SOUNDS ---
    assets["BACK_SOUND"]        = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "background.wav"))
    assets["EAT_SOUND"]         = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "apple_eat.wav"))
    assets["BONUS_SHOW_SOUND"]  = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "bonus_show.wav"))
    assets["BONUS_HIDE_SOUND"]  = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "bonus_hide.wav"))
    assets["DIR_SOUND"]         = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "change_dir.wav"))
    assets["DEAD_SOUND"]        = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "dead.wav"))
    assets["GHOST_SOUND"]       = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "ghost.wav"))
    assets["SHRINK_SOUND"]      = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "shrink.wav"))
    assets["SLOW_SOUND"]        = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "slowdown.wav"))
    assets["SPEED_SOUND"]       = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "speedup.wav"))

    assets["FONT_DIR"] = os.path.join(FONTS_DIR, "Pixeboy.ttf")

    return assets
