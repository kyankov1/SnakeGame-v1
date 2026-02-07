import pygame
from assets import load_assets
from snake_game.game import Game
from snake_game.menu import start_menu
from snake_game.settings import WIDTH, HEIGHT, APP_WIDTH, APP_HEIGHT

pygame.init()
pygame.mixer.init()

WIN = pygame.display.set_mode((APP_WIDTH, APP_HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("Snake")

GAME_SURFACE = pygame.Surface((WIDTH, HEIGHT))

ASSETS = load_assets()

def main() -> None:
    #ASSETS["BACK_SOUND"].play()
    player_name = start_menu(WIN, ASSETS)
    game = Game(WIN, GAME_SURFACE, ASSETS)
    game.play(player_name)
    pygame.quit()

if __name__ == "__main__":
    main()
