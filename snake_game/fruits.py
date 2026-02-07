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



def generate_apple_rect(snake, map, bonus) -> pygame.Rect: #Генериране на ябълка
    while True:
        x = random.randrange(0, WIDTH, STEP)
        y = random.randrange(0, HEIGHT, STEP)
        if map.borders_pixels[x][y] == 1:
            continue
        rect = pygame.Rect(x, y, STEP, STEP)
        if rect.collidelist(snake.rect) == -1 and not bonus.rect:
            return rect
        elif rect.collidelist(snake.rect) == -1 and bonus.rect and not rect.colliderect(bonus.rect):
            return rect
class Apple:
    def __init__(self, assets) -> None:
        self.rect = None #Самата ябълка
        self.assets = assets #Изображение
        self.grid_X = -10 #Начални стоийности
        self.grid_Y = -10
    
    def generate(self, snake, map, bonus) -> None: #Генериране
        self.rect = generate_apple_rect(snake, map, bonus)
        self.grid_X = self.rect.centerx // STEP
        self.grid_Y = self.rect.centery // STEP

    def draw(self, SURFACE) -> None: #Изобразяване
        if self.rect:
            SURFACE.blit(self.assets["APPLE_IMG"], self.rect)

def generate_bonus_rect(snake, map, apple) -> pygame.Rect: #Генериране на бонус
    while True:
            x = random.randrange(0, WIDTH, STEP)
            y = random.randrange(0, HEIGHT, STEP)
            if map.borders_pixels[x][y] == 1:
                continue
            rect = pygame.Rect(x, y, STEP, STEP)
            if rect.collidelist(snake.rect) == -1 and not rect.colliderect(apple.rect):
                return rect
            
class Bonus:
    def __init__(self, assets) -> None:
        self.name = None #Име
        self.rect = None #Самият бонус
        self.assets = assets #Изображения

        self.grid_X = -10 #Позиция
        self.grid_Y = -10

        self.active = False #Дали има бонус на картата
        self.spawn_time = 0 #Кога се е появил
        self.duration_ms = 0 #Колко време ще стои на картата

        self.effect_active = False #Дали е взет
        self.effect_start = 0 #Кога е взет
        self.effect_duration = 0 #Кога ще спре
        
    def generate(self, snake, map, apple, duration_ms = 5000) -> None: #Генериране
        if self.active:
            return
        self.assets["BONUS_SHOW_SOUND"].play()

        self.name = random.choice(BONUS_NAMES)
        self.rect = generate_bonus_rect(snake, map, apple)
        self.grid_X = self.rect.centerx
        self.grid_Y = self.rect.centery
        self.spawn_time = pygame.time.get_ticks()
        self.duration_ms = duration_ms
        self.active = True

    def activate(self, game, effect_duration = 7000) -> None: #Активирай бонуса
        self.active = False
        self.rect = None #Няма бонус на картата
        self.grid_X = -10
        self.grid_Y = -10
        self.effect_active = True
        self.effect_start = pygame.time.get_ticks()
        self.effect_duration = effect_duration

        if self.name == "ghost":
            self.assets["GHOST_SOUND"].play()
            game.score += 2
            game.snake.ghost_mode = True
        if self.name == "shrink":
            self.assets["SHRINK_SOUND"].play()
            game.score += 2
            game.snake.remove_tail(3)
        if self.name == "slowdown":
            self.assets["SLOW_SOUND"].play()
            if game.speed > FPS_LOW:
                game.score += 2
                game.speed = max(FPS_LOW, game.speed - 20)
        if self.name == "speedup":
            self.assets["SPEED_SOUND"].play()
            if game.speed < FPS_CAP:
                game.score += 5
                game.speed = min(FPS_CAP, game.speed + 20)

    def deactivate(self, game) -> None: #Деактивирай
        self.effect_active = False
        
        if self.name == "ghost":
            game.snake.ghost_mode = False
        if self.name == "slowdown":
            if game.speed < FPS_CAP:
                game.speed = min(FPS_CAP, game.speed + 20)
        if self.name == "speedup":
            if game.speed > FPS_LOW:
                game.speed = max(FPS_LOW, game.speed - 20)

    def update(self, game) -> None: #Обновяване на параметрите при всеки тик
        now = pygame.time.get_ticks()
        if game.paused or game.game_over:
            return
        
        self.spawn_time += game.pause_duration
        self.effect_start += game.pause_duration

        if self.active and now - self.spawn_time >= self.duration_ms:
            self.assets["BONUS_HIDE_SOUND"].play()
            self.active = False
            self.rect = None
            
        if self.effect_active and now - self.effect_start >= self.effect_duration:
            if self.name != "shrink":
                self.assets["BONUS_HIDE_SOUND"].play()
            self.deactivate(game)
            

    def draw(self, SURFACE) -> None: #Изобразяване на бонуса
        if self.active and self.rect:
            if self.name == "ghost":
                SURFACE.blit(self.assets["GHOST_IMG"], self.rect)
            if self.name == "shrink":
                SURFACE.blit(self.assets["SHRINK_IMG"], self.rect)
            if self.name == "slowdown":
                SURFACE.blit(self.assets["SLOW_IMG"], self.rect)
            if self.name == "speedup":
                SURFACE.blit(self.assets["SPEED_IMG"], self.rect)

    def draw_effect_ui(self, game, x, y, width = 140, height = 14) -> None: #Изобразяване на progress bar-a за бонуса
        if not self.effect_active:
            return

        if self.name and self.name != "shrink":
            WIN = pygame.display.get_surface()
            now = pygame.time.get_ticks()

            remaining = max(0, self.effect_duration - (now - self.effect_start - game.pause_duration))
            ratio = remaining / self.effect_duration

            #Фон
            bg = pygame.Rect(x, y, width, height)
            pygame.draw.rect(WIN, (40, 40, 40), bg, border_radius=6)
            color = BONUS_COLORS.get(self.name, (0, 200, 0))

            #Прогрес
            fg = pygame.Rect(
                x,
                y,
                int(width * ratio),
                height
            )
            pygame.draw.rect(WIN, color, fg, border_radius=6)
            #Рамка
            pygame.draw.rect(WIN, (255, 255, 255), bg, 1, border_radius=6)

