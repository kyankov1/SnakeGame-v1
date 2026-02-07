import pygame
import pytest
from collections import deque
from snake_game.game import Game
from snake_game.snake import Snake
from snake_game.fruits import Apple, Bonus
from snake_game.map import Map

pygame.init()

# Dummy assets с работещи функции за .play()
class DummySound:
    def play(self):
        pass
class DummyFont:
    def render(self, text, antialias, color):
        return pygame.Surface((10, 10))
    
class DummyAssets(dict):
    def __init__(self):
        super().__init__()
        self["DIR_SOUND"] = DummySound()
        self["DEAD_SOUND"] = DummySound()
        self["EAT_SOUND"] = DummySound()
        self["BONUS_SHOW_SOUND"] = DummySound()
        self["BONUS_HIDE_SOUND"] = DummySound()
        self["GHOST_SOUND"] = DummySound()
        self["SHRINK_SOUND"] = DummySound()
        self["SLOW_SOUND"] = DummySound()
        self["SPEED_SOUND"] = DummySound()
        # Dummy images – Pygame surface вместо None
        self["HEAD_IMG"] = pygame.Surface((10, 10))
        self["DEAD_IMG"] = pygame.Surface((10, 10))
        self["OPEN_IMG"] = pygame.Surface((10, 10))
        self["TONGUE_IMG"] = pygame.Surface((5, 5))
        self["APPLE_IMG"] = pygame.Surface((10, 10))
        self["GHOST_IMG"] = pygame.Surface((10, 10))
        self["SHRINK_IMG"] = pygame.Surface((10, 10))
        self["SLOW_IMG"] = pygame.Surface((10, 10))
        self["SPEED_IMG"] = pygame.Surface((10, 10))

        self["FONT_DIR"] = None

@pytest.fixture
def game_fixture():
    pygame.init()
    window = pygame.display.set_mode((800, 600))
    surface = pygame.Surface((800, 600))
    assets = DummyAssets()
    game = Game(window, surface, assets)
    return game
def test_handle_event_pause_and_restart(game_fixture):
    game = game_fixture

    # ESC -> пауза
    esc_event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_ESCAPE})
    pygame.event.post(esc_event)
    game.handle_event()
    assert game.paused is True

    # ESC -> отпуска паузата
    pygame.event.post(esc_event)
    game.handle_event()
    assert game.paused is False

    # R -> рестарт
    game.score = 10
    game.game_over = True
    r_event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_r})
    pygame.event.post(r_event)
    game.handle_event()
    assert game.score == 0
    assert game.paused is False
    assert game.game_over is False


