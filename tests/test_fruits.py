import pygame
import pytest

from snake_game.fruits import Apple, Bonus, generate_apple_rect, generate_bonus_rect
from snake_game.snake import Snake
from snake_game.map import Map
from snake_game.settings import STEP

pygame.init()

class DummySound:   #Заради play функцията
    def play(self) -> None:
        pass

class DummyGame:
    def __init__(self, snake) -> None:
        self.snake = snake
        self.score = 0
        self.speed = 50
        
        self.paused = False #Дали е паузирана
        self.pause_start = 0 #Кога е паузирана
        self.pause_duration = 0 #Колко време е паузирана

        self.game_over = False #Дали има game over
        self.won = False

def make_assets() -> dict[str, DummySound | None]:
    return {
        "DIR_SOUND": DummySound(),
        "DEAD_SOUND": DummySound(),
        "EAT_SOUND": DummySound(),
        "HEAD_IMG": None,
        "OPEN_IMG": None,
        "DEAD_IMG": None,
        "TONGUE_IMG": None,
        "BONUS_SHOW_SOUND": DummySound(),
        "BONUS_HIDE_SOUND": DummySound(),
        "GHOST_SOUND": DummySound(),
        "SPEED_SOUND": DummySound()
    }
assets = make_assets()

def test_generate_apple_rect_not_on_snake() -> None:
    snake = Snake(assets)
    game_map = Map()
    bonus = Bonus(assets)

    rect = generate_apple_rect(snake, game_map, bonus)
    assert rect.collidelist(snake.rect) == -1


def test_apple_generate_sets_grid() -> None:
    snake = Snake(assets)
    game_map = Map()
    bonus = Bonus(assets)

    apple = Apple({})
    apple.generate(snake, game_map, bonus)

    assert apple.rect is not None
    assert apple.grid_X >= 0
    assert apple.grid_Y >= 0


def test_bonus_generate_sets_active() -> None:
    snake = Snake(assets)
    game_map = Map()
    apple = Apple({})
    apple.rect = pygame.Rect(300, 300, 20, 20)

    bonus = Bonus(assets)
    bonus.generate(snake, game_map, apple)

    assert bonus.active is True
    assert bonus.rect is not None
    assert bonus.name is not None


def test_bonus_activate_ghost() -> None:
    snake = Snake(assets)
    game = DummyGame(snake)
    bonus = Bonus(assets)

    bonus.name = "ghost"
    bonus.activate(game)

    assert snake.ghost_mode is True
    assert bonus.effect_active is True


def test_bonus_deactivate_ghost() -> None:
    snake = Snake(assets)
    game = DummyGame(snake)
    bonus = Bonus(assets)

    bonus.name = "ghost"
    bonus.effect_active = True
    snake.ghost_mode = True

    bonus.deactivate(game)

    assert snake.ghost_mode is False
    assert bonus.effect_active is False


def test_bonus_activate_speedup() -> None:
    snake = Snake(assets)
    game = DummyGame(snake)
    bonus = Bonus(assets)

    bonus.name = "speedup"
    game.speed = 100
    bonus.activate(game)

    assert game.speed > 100
    assert bonus.effect_active is True


def test_bonus_deactivate_speedup() -> None:
    snake = Snake(assets)
    game = DummyGame(snake)
    bonus = Bonus(assets)

    bonus.name = "speedup"
    game.speed = 70
    bonus.effect_active = True

    bonus.deactivate(game)

    assert game.speed == 50


def test_bonus_update_hides_after_duration() -> None:
    snake = Snake(assets)
    game = DummyGame(snake)
    bonus = Bonus(assets)

    bonus.active = True
    bonus.rect = pygame.Rect(0, 0, 20, 20)
    bonus.spawn_time = pygame.time.get_ticks() - 6000
    bonus.duration_ms = 5000

    bonus.update(game)

    assert bonus.active is False
    assert bonus.rect is None
