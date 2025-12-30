import pygame
import random
from snake_game.settings import STEP, WIDTH, HEIGHT, FPS_CAP, FPS_LOW

BONUS_NAMES = ["ghost", "shrink", "slowdown", "speedup"]
BONUS_COLORS = {
    "ghost": (255, 255, 255),   # ghost – бяло
    "shrink": (255, 200, 0),   # shrink – жълто
    "slowdown": (255, 0, 200),   # slowdown – лилаво
    "speedup": (0, 120, 255),   # speedup – синьо
}



def generate_apple_rect(snake, map):
    while True:
        x = random.randrange(0, WIDTH, STEP)
        y = random.randrange(0, HEIGHT, STEP)
        if map.borders_pixels[x][y] == 1:
            continue
        rect = pygame.Rect(x, y, STEP, STEP)
        if rect.collidelist(snake.rect) == -1:
            return rect
        
class Apple:
    def __init__(self):
        self.rect = None
        self.grid_X = -10
        self.grid_Y = -10
    def generate(self, snake, map):
        self.rect = generate_apple_rect(snake, map)
        self.grid_X = self.rect.centerx // STEP
        self.grid_Y = self.rect.centery // STEP

    def draw(self, SURFACE):
        if self.rect:
            from main import APPLE_IMG
            SURFACE.blit(APPLE_IMG, self.rect)

def generate_bonus_rect(snake, map, apple):
    while True:
            x = random.randrange(0, WIDTH, STEP)
            y = random.randrange(0, HEIGHT, STEP)
            if map.borders_pixels[x][y] == 1:
                continue
            rect = pygame.Rect(x, y, STEP, STEP)
            if rect.collidelist(snake.rect) == -1 and not rect.colliderect(apple.rect):
                return rect
            
class Bonus:
    def __init__(self):
        self.name = None
        self.rect = None

        self.grid_X = -10
        self.grid_Y = -10

        self.active = False
        self.spawn_time = 0
        self.duration_ms = 0

        self.effect_active = False
        self.effect_start = 0
        self.effect_duration = 0
        
    def generate(self, snake, map, apple, duration_ms=5000):
        if self.active:
            return
        from main import BONUS_SHOW_SOUND
        BONUS_SHOW_SOUND.play()

        self.name = random.choice(BONUS_NAMES)
        self.rect = generate_bonus_rect(snake, map, apple)
        self.grid_X = self.rect.centerx
        self.grid_Y = self.rect.centery
        self.spawn_time = pygame.time.get_ticks()
        self.duration_ms = duration_ms
        self.active = True
        

    def remaining_time(self):
        elapsed = pygame.time.get_ticks() - self.spawn_time
        return max(0, self.duration_ms - elapsed)

    def activate(self, game, effect_duration = 7000):
        self.active = False
        self.rect = None
        self.grid_X = -10
        self.grid_Y = -10
        self.effect_active = True
        self.effect_start = pygame.time.get_ticks()
        self.effect_duration = effect_duration

        if self.name == "ghost":
            from main import GHOST_SOUND
            GHOST_SOUND.play()
            game.score += 2
            game.snake.ghost_mode = True
        if self.name == "shrink":
            from main import SHRINK_SOUND
            SHRINK_SOUND.play()
            game.score += 2
            game.snake.remove_tail(3)
        if self.name == "slowdown":
            from main import SLOW_SOUND
            SLOW_SOUND.play()
            game.score += 2
            if game.speed > FPS_LOW:
                game.speed = max(FPS_LOW, game.speed - 20)
        if self.name == "speedup":
            from main import SPEED_SOUND
            SPEED_SOUND.play()
            game.score += 5
            if game.speed < FPS_CAP:
                game.speed = min(FPS_CAP, game.speed + 20)

    def deactivate(self, game):
        self.effect_active = False
        

        if self.name == "ghost":
            game.snake.ghost_mode = False
        if self.name == "slowdown":
            if game.speed < FPS_CAP:
                game.speed = min(FPS_CAP, game.speed + 20)
        if self.name == "speedup":
            if game.speed > FPS_LOW:
                game.speed = max(FPS_LOW, game.speed - 20)

    def update(self, game):
        now = pygame.time.get_ticks()
        if game.paused or game.game_over:
            return
        
        self.spawn_time += game.pause_duration
        self.effect_start += game.pause_duration

        if self.active and now - self.spawn_time >= self.duration_ms:
            from main import BONUS_HIDE_SOUND
            BONUS_HIDE_SOUND.play()
            self.active = False
            self.rect = None
            
        if self.effect_active and now - self.effect_start >= self.effect_duration:
            if self.name != "shrink":
                from main import BONUS_HIDE_SOUND
                BONUS_HIDE_SOUND.play()
            self.deactivate(game)
            

    def draw(self, SURFACE):
        if self.active and self.rect:
            if self.name == "ghost":
                from main import GHOST_IMG
                SURFACE.blit(GHOST_IMG, self.rect)
            if self.name == "shrink":
                from main import SHRINK_IMG
                SURFACE.blit(SHRINK_IMG, self.rect)
            if self.name == "slowdown":
                from main import SLOW_IMG
                SURFACE.blit(SLOW_IMG, self.rect)
            if self.name == "speedup":
                from main import SPEED_IMG
                SURFACE.blit(SPEED_IMG, self.rect)

    def draw_effect_ui(self, game, x, y, width=140, height=14):
        if not self.effect_active:
            return

        if self.name and self.name != "shrink":
            WIN = pygame.display.get_surface()
            now = pygame.time.get_ticks()

            remaining = max(0, self.effect_duration - (now - self.effect_start - game.pause_duration))
            ratio = remaining / self.effect_duration

            # фон (тъмен)
            bg = pygame.Rect(x, y, width, height)
            pygame.draw.rect(WIN, (40, 40, 40), bg, border_radius=6)
            color = BONUS_COLORS.get(self.name, (0, 200, 0))

            # прогрес
            fg = pygame.Rect(
                x,
                y,
                int(width * ratio),
                height
            )
            pygame.draw.rect(WIN, color, fg, border_radius=6)
            # рамка
            pygame.draw.rect(WIN, (255, 255, 255), bg, 1, border_radius=6)

