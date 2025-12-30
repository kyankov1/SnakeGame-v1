from enum import Enum, auto
import pygame
import os
import random
from snake_game.settings import BONUS_RATE, FPS, FPS_CAP, STEP
from snake_game.map import Map
from snake_game.snake import Snake
from snake_game.fruits import Apple, Bonus
from snake_game.utils import draw_window
from snake_game.menu import start_menu
from snake_game.highscore import save_highscore


def close_window():
    pygame.quit()

class Game:
    def __init__(self, window, surface):
     #   self.WIN = open_window()
        self.window = window
        self.surface = surface
        self.run = False

        self.map = Map()
        self.snake = Snake()
        self.score = 0
        self.last_bonus_score = 0

        self.apple = Apple()
        self.apple.generate(self.snake, self.map)
        self.bonus = Bonus()

        self.speed = FPS

        self.paused = False
        self.pause_start = 0
        self.pause_duration = 0

        self.game_over = False

    def handle_event(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                self.run = False
                return
            elif event.type == pygame.VIDEORESIZE:
                self.WIN = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE and not self.game_over:
                    self.snake.direction_queue.clear()
                    self.paused = not self.paused
                    if self.paused:
                        self.pause_start = pygame.time.get_ticks()
                elif event.key == pygame.K_r:
                    self.snake = Snake()
                    self.apple.generate(self.snake, self.map)
                    self.bonus = Bonus()
                    self.score = 0
                    self.speed = FPS

                    self.paused = False
                    self.pause_start = 0
                    self.pause_duration = 0

                    self.game_over = False

                elif not self.paused and not self.game_over:
                    self.snake.enqueue_direction(event)


    def run_tick(self, player_name):
        if self.paused:
            now = pygame.time.get_ticks()
            self.pause_duration = now - self.pause_start
        if not self.paused and not self.game_over:
            self.bonus.update(self)
            self.pause_start = 0
            self.pause_duration = 0

            self.snake.apply_next_direction()
            self.snake.move_snake(self.map)
            if self.snake.collided:
                self.game_over = True
                save_highscore(player_name, self.score)            
            if (
                not self.bonus.active
                and not self.bonus.effect_active
                and self.score != 0
                and self.score % BONUS_RATE == 0
                and self.score != self.last_bonus_score):

                self.bonus.generate(self.snake, self.map, self.apple)
                self.last_bonus_score = self.score

            if self.apple.rect and self.snake.head.colliderect(self.apple.rect):    
                self.snake.eat_apple(self)
                self.apple.generate(self.snake, self.map)

            if self.bonus.active and self.bonus.rect and self.snake.head.colliderect(self.bonus.rect):
                self.bonus.activate(self)
    

        draw_window(self.window, self.surface, 
                    self, self.map, self.snake, self.apple, self.bonus, 
                    self.paused, self.game_over, self.score, self.speed)

    def play(self, player_name):
        clock = pygame.time.Clock()
        self.run = True
        while self.run:
            clock.tick(self.speed)
            self.handle_event()
            if self.run:
                self.run_tick(player_name)


