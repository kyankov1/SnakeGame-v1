import pygame
import pytest
from collections import deque

from snake_game.snake import Snake
from snake_game.map import Map
from snake_game.game import Game
from snake_game.settings import STEP


pygame.init()

class DummySound:
    def play(self):
        pass

class DummyGame:
    def __init__(self):
        self.score = 0
        self.speed = 50


def make_assets():
    surf = pygame.Surface((STEP, STEP))
    return {
        "DIR_SOUND": DummySound(),
        "DEAD_SOUND": DummySound(),
        "EAT_SOUND": DummySound(),
        "HEAD_IMG": surf,
        "OPEN_IMG": surf,
        "DEAD_IMG": surf,
        "TONGUE_IMG": surf,
    }


# @pytest.fixture
# def snake():
#     return Snake(assets=make_assets(), snake_size=6, speed_px=2)

def test_enqueue_direction_adds_direction():
    snake = Snake(assets=make_assets())
    event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_w)
    snake.enqueue_direction(event)

    assert snake.direction_queue[-1] == "NORTH"

def test_enqueue_direction_no_duplicate():
    snake = Snake(assets=make_assets())
    event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_w)

    snake.enqueue_direction(event)
    snake.enqueue_direction(event)

    assert len(snake.direction_queue) == 1

def test_direction_does_not_change_when_not_on_grid():
    snake = Snake(assets=make_assets())
    snake.pixel_X = STEP + 3
    snake.pixel_Y = STEP

    snake.direction_queue.append("NORTH")
    snake.apply_next_direction()

    assert snake.facing == "EAST"

def test_direction_changes_when_on_grid():
    snake = Snake(assets=make_assets())
    snake.pixel_X = STEP * 5
    snake.pixel_Y = STEP * 5

    snake.direction_queue.append("NORTH")
    snake.apply_next_direction()

    assert snake.facing == "NORTH"

def test_apply_next_direction_blocks_reverse():
    snake = Snake(assets=make_assets())
    snake.facing = "EAST"
    snake.direction_queue.append("WEST")

    snake.apply_next_direction()

    assert snake.facing == "EAST"

def test_get_new_head_moves_correctly():
    snake = Snake(assets=make_assets())
    snake.facing = "NORTH"
    snake.pixel_X = 50
    snake.pixel_Y = 50

    rect = snake.get_new_head()

    assert rect.y == 50 - snake.speed_px

def test_add_new_head_updates_position():
    snake = Snake(assets=make_assets())
    new_head = pygame.Rect(30, 40, STEP, STEP)
    snake.rect = deque()

    snake.add_new_head(new_head)

    assert snake.pixel_X == 30
    assert snake.pixel_Y == 40

def test_wall_collision_detects_wall():
    snake = Snake(assets=make_assets())
    map = Map()
    snake.ghost_mode = False

    map.borders_pixels[10][10] = 1
    rect = pygame.Rect(10, 10, STEP, STEP)

    assert snake.check_wall_collision(rect, map) is True

def test_move_snake_hits_wall():
    snake = Snake(assets=make_assets())
    map = Map()
    map.borders_pixels[snake.pixel_X + snake.speed_px][snake.pixel_Y] = 1

    result = snake.move_snake(map)

    assert result is False
    assert snake.collided is True

def test_no_false_collision_with_near_segments():
    snake = Snake(assets=make_assets(), snake_size=6, speed_px=4)
    map = Map()

    for _ in range(10):
        snake.move_snake(map)

    assert snake.collided is False

def test_collision_with_body():
    snake = Snake(assets=make_assets(), snake_size=4, speed_px=4)
    map = Map()

    # Движим се надясно
    for _ in range(snake.segment_iterations):
        snake.move_snake(map)

    # Надолу
    snake.facing = "SOUTH"
    for _ in range(snake.segment_iterations):
        snake.move_snake(map)

    # Наляво
    snake.facing = "WEST"
    for _ in range(snake.segment_iterations):
        snake.move_snake(map)

    # Нагоре
    snake.facing = "NORTH"
    for _ in range(snake.segment_iterations):
        snake.move_snake(map)

    assert snake.collided is True

def test_eat_apple_increases_segments_and_score():
    snake = Snake(assets=make_assets())
    game = DummyGame()
    old_segments = snake.segments

    snake.eat_apple(game)

    assert snake.segments == old_segments + 1
    assert game.score == 1
    assert snake.cycles_to_enlarge > 0

