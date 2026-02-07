from enum import Enum, auto
import pygame
import os
import random
from snake_game.settings import BONUS_RATE, FPS, BACKGROUND_COLOR, WIDTH, HEIGHT,APP_WIDTH, APP_HEIGHT
from snake_game.map import Map
from snake_game.snake import Snake
from snake_game.fruits import Apple, Bonus
from snake_game.menu import start_menu
from snake_game.highscore import save_highscore
from snake_game.utils import draw_out_of_focus, draw_pause_menu, draw_game_over_menu, draw_win_menu, draw_score, draw_speed


def close_window() -> None:
    pygame.quit()

class Game:
    def __init__(self, window, surface, assets) -> None:
        self.window = window #Целият прозорец
        self.surface = surface #Самата игра
        self.assets = assets #Изображения и аудио
        self.run = False #Дали е пусната играта

        self.map = Map() #Карта
        self.snake = Snake(self.assets) #Змия
        self.score = 0 #Точки
        self.last_bonus_score = 0 #Точките, при които се е появил последният бонус

        self.bonus = Bonus(assets) #Бонус
        self.apple = Apple(assets) #Ябълка
        self.apple.generate(self.snake, self.map, self.bonus) #Генериране на първата ябълка
        

        self.speed = FPS #Скорост

        self.paused = False #Дали е паузирана
        self.pause_start = 0 #Кога е паузирана
        self.pause_duration = 0 #Колко време е паузирана

        self.game_over = False #Дали има game over
        self.won = False


    def draw(self) -> None:

        #Рисуване на самата игра
        self.surface.fill(BACKGROUND_COLOR)

        self.map.draw(self.surface)
        self.snake.draw(self.apple, self.surface)
        self.apple.draw(self.surface)
        self.bonus.draw(self.surface)

        if self.won:
            draw_out_of_focus(self.surface, self.assets)
            draw_win_menu(self.surface, self.assets)
        if self.paused:
            draw_out_of_focus(self.surface, self.assets)
            draw_pause_menu(self.surface, self.assets)
        if self.game_over:
            draw_out_of_focus(self.surface, self.assets)
            draw_game_over_menu(self.surface, self.assets)

        

        #Скалираме към прозореца
        window_w, window_h = self.window.get_size()

        scale = min(window_w / APP_WIDTH, window_h / APP_HEIGHT)
        scaled_w = int(WIDTH * scale)
        scaled_h = int(HEIGHT * scale)

        scaled_surface = pygame.transform.scale(self.surface, (scaled_w, scaled_h))

        offset_x = (window_w - scaled_w) // 2
        offset_y = (window_h - scaled_h) // 2

        self.window.fill((0, 0, 0))
        self.window.blit(scaled_surface, (offset_x, offset_y))

        #Менюта, които не се скалират
        draw_score(self.window, self.assets, self.score)
        draw_speed(self.window, self.assets, self.speed)
        self.bonus.draw_effect_ui(self, x=window_w // 2 - 70, y = 20)

        pygame.display.update()
    def handle_event(self) -> None: #Обработва входна операция
        for event in pygame.event.get():
            if event.type == pygame.QUIT: #Затваряне
                pygame.quit()
                self.run = False
                return
            elif event.type == pygame.VIDEORESIZE: #Съразмеряване
                self.WIN = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE and not self.game_over: #Пауза
                    self.snake.direction_queue.clear()
                    self.paused = not self.paused
                    if self.paused:
                        self.pause_start = pygame.time.get_ticks()
                elif event.key == pygame.K_r: #Рестарт
                    self.snake = Snake(self.assets)
                    self.apple.generate(self.snake, self.map, self.bonus)
                    self.bonus = Bonus(self.assets)
                    self.score = 0
                    self.speed = FPS

                    self.paused = False
                    self.pause_start = 0
                    self.pause_duration = 0

                    self.game_over = False

                elif not self.paused and not self.game_over: #Останали бутони
                    self.snake.enqueue_direction(event)


    def run_tick(self, player_name) -> None: #Изпълняване на итерация
        if self.paused: #Отброяване на времето в пауза ако сме в пауза
            now = pygame.time.get_ticks()
            self.pause_duration = now - self.pause_start
        if not self.paused and not self.game_over and not self.won:
            self.bonus.update(self) #Актуализиране на времената на бонуса
            self.pause_start = 0 #Не сме в пауза
            self.pause_duration = 0
            #Движение на змията
            self.snake.apply_next_direction() 
            self.snake.move_snake(self.map)
            
            if self.snake.collided: #Ако се е блъснала
                self.game_over = True
                save_highscore(player_name, self.score)    
            else: 
                if self.apple.rect and self.snake.head.colliderect(self.apple.rect):   #Ако се е сблъскала с ябълка 
                    self.snake.eat_apple(self) #Изяжда я
                    if self.snake.segments == self.map.free_tiles: #Проверява дали змията запълва екрана
                        self.won = True
                        save_highscore(player_name, self.score)
                        return
                    self.apple.generate(self.snake, self.map, self.bonus)   #Ако не, генерира се нова ябълка   
                if (
                    not self.bonus.active
                    and not self.bonus.effect_active
                    and self.score != 0
                    and self.score % BONUS_RATE == 0
                    and self.score != self.last_bonus_score): #Генериране на бонус при необходимите условия

                    self.bonus.generate(self.snake, self.map, self.apple)
                    self.last_bonus_score = self.score
                    
                if self.bonus.active and self.bonus.rect and self.snake.head.colliderect(self.bonus.rect):
                    self.bonus.activate(self) #При сблъсък на бонус, се активира
    
        self.draw() #Изобразява се всичко на екрана

    def play(self, player_name) -> None: #Кара да върви играта
        clock = pygame.time.Clock()
        self.run = True
        while self.run:
            clock.tick(self.speed)
            self.handle_event()
            if self.run:
                self.run_tick(player_name)


