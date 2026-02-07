import pygame
import pytest
from snake_game.game import Game


pygame.init()

class DummySound: #Заради play функцията
    def play(self) -> None:
        pass
    

def make_assets() -> dict[str, DummySound | None]:
    return{
        "DIR_SOUND": DummySound(),
        "DEAD_SOUND": DummySound(),
        "EAT_SOUND": DummySound(),
        "BONUS_SHOW_SOUND": DummySound(),
        "BONUS_HIDE_SOUND": DummySound(),
        "GHOST_SOUND": DummySound(),
        "SHRINK_SOUND": DummySound(),
        "SLOW_SOUND": DummySound(),
        "SPEED_SOUND": DummySound(),

        "HEAD_IMG": None,
        "DEAD_IMG": None,
        "OPEN_IMG": None,
        "TONGUE_IMG": None,
        "APPLE_IMG": None,
        "GHOST_IMG": None,
        "SHRINK_IMG": None,
        "SLOW_IMG": None,
        "SPEED_IMG": None,

        "FONT_DIR": None
    }
assets = make_assets()

def create_game() -> Game:
    pygame.init()
    window = pygame.display.set_mode((800, 600))
    surface = pygame.Surface((800, 600))
    game = Game(window, surface, assets)
    return game

def test_handle_event_pause_and_restart() -> None:
    game = create_game()

    esc_event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_ESCAPE})
    pygame.event.post(esc_event)
    game.handle_event()
    assert game.paused is True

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


