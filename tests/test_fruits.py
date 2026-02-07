import pygame
import pytest
from collections import deque

from snake_game.fruits import Apple, Bonus, generate_apple_rect, generate_bonus_rect


pygame.init()


# ---------- DUMMIES ----------

class DummySound:
    def play(self):
        pass


class DummyAssets(dict):
    def __init__(self):
        super().__init__({
            "BONUS_SHOW_SOUND": DummySound(),
            "BONUS_HIDE_SOUND": DummySound(),
            "GHOST_SOUND": DummySound(),
            "SHRINK_SOUND": DummySound(),
            "SLOW_SOUND": DummySound(),
            "SPEED_SOUND": DummySound(),
        })


class DummySnake:
    def __init__(self):
        self.rect = deque([pygame.Rect(100, 100, 20, 20)])
        self.ghost_mode = False

    def remove_tail(self, n):
        pass


class DummyMap:
    def __init__(self):
        # празна карта без стени
        self.borders_pixels = [[0] * 800 for _ in range(800)]


class DummyGame:
    def __init__(self, snake):
        self.snake = snake
        self.score = 0
        self.speed = 100
        self.paused = False
        self.game_over = False
        self.pause_duration = 0


# ---------- TESTS ----------

def test_generate_apple_rect_not_on_snake():
    snake = DummySnake()
    game_map = DummyMap()

    class DummyBonus:
        rect = None

    rect = generate_apple_rect(snake, game_map, DummyBonus())
    assert rect.collidelist(snake.rect) == -1


def test_apple_generate_sets_grid():
    snake = DummySnake()
    game_map = DummyMap()
    assets = {}

    class DummyBonus:
        rect = None

    apple = Apple(assets)
    apple.generate(snake, game_map, DummyBonus())

    assert apple.rect is not None
    assert apple.grid_X >= 0
    assert apple.grid_Y >= 0


def test_bonus_generate_sets_active():
    snake = DummySnake()
    game_map = DummyMap()
    apple = Apple({})
    apple.rect = pygame.Rect(300, 300, 20, 20)

    bonus = Bonus(DummyAssets())
    bonus.generate(snake, game_map, apple)

    assert bonus.active is True
    assert bonus.rect is not None
    assert bonus.name is not None


def test_bonus_activate_ghost():
    snake = DummySnake()
    game = DummyGame(snake)
    bonus = Bonus(DummyAssets())

    bonus.name = "ghost"
    bonus.activate(game)

    assert snake.ghost_mode is True
    assert bonus.effect_active is True


def test_bonus_deactivate_ghost():
    snake = DummySnake()
    game = DummyGame(snake)
    bonus = Bonus(DummyAssets())

    bonus.name = "ghost"
    bonus.effect_active = True
    snake.ghost_mode = True

    bonus.deactivate(game)

    assert snake.ghost_mode is False
    assert bonus.effect_active is False


def test_bonus_activate_speedup():
    snake = DummySnake()
    game = DummyGame(snake)
    bonus = Bonus(DummyAssets())

    bonus.name = "speedup"
    game.speed = 100
    bonus.activate(game)

    assert game.speed > 100
    assert bonus.effect_active is True


def test_bonus_deactivate_speedup():
    snake = DummySnake()
    game = DummyGame(snake)
    bonus = Bonus(DummyAssets())

    bonus.name = "speedup"
    game.speed = 70
    bonus.effect_active = True

    bonus.deactivate(game)

    assert game.speed == 50


def test_bonus_update_hides_after_duration():
    snake = DummySnake()
    game = DummyGame(snake)
    bonus = Bonus(DummyAssets())

    bonus.active = True
    bonus.rect = pygame.Rect(0, 0, 20, 20)
    bonus.spawn_time = pygame.time.get_ticks() - 6000
    bonus.duration_ms = 5000

    bonus.update(game)

    assert bonus.active is False
    assert bonus.rect is None
