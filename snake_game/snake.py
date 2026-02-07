import pygame
from itertools import islice
from collections import deque
from snake_game.settings import WIDTH, HEIGHT, APP_WIDTH, APP_HEIGHT, STEP, SPEED_PX, FPS, FPS_CAP, SNAKE_SIZE, SNAKE_COLOR, SNAKE_COLOR2, OPPOSITE, DEFAULT_FACING

class Snake:
    def __init__(self, assets, snake_size = SNAKE_SIZE, speed_px = SPEED_PX, speed = FPS, color1 = SNAKE_COLOR, color2 = SNAKE_COLOR2, facing = DEFAULT_FACING) -> None:
        start_X = APP_WIDTH // 2 #Стартова позиция в пиксели
        start_Y = APP_HEIGHT // 2
        self.speed_px = speed_px #Колко пиксела се отмества змията при една итерация
        self.rect = deque(pygame.Rect(start_X - i * speed_px, start_Y, STEP, STEP) 
                          for i in range(STEP//speed_px * (snake_size-1)+2)) #Тялото на змията
        self.head = self.rect[0] #Главата на змията

        self.apples_eaten = 0 #Изядени ябълки
        self.color1 = color1 #Цветове
        self.color2 = color2
        self.facing = facing #Посока
        self.cycles_to_enlarge = 0 #Броят итерации за оголемяване на змията при изядена ябълка
        self.ghost_mode = False #Режим дух, за да няма колизии
        self.collided = False #Дали има колизия

        self.pixel_X = self.rect[0].x #Позиция на змията в пиксели
        self.pixel_Y = self.rect[0].y
        self.grid_X = self.rect[0].centerx // STEP #Позиция на змията в грида
        self.grid_Y = self.rect[0].centery // STEP
        self.segment_iterations = STEP // speed_px #Брой итерации за един сегмент на змията
        self.segments = snake_size #Сегменти на змията
        self.direction_queue = deque(maxlen=2) #Опашка от посоки, подадени от играча с размер 2, за да не се губи input

        self.assets = assets #Звуци и изображения
    
    def enqueue_direction(self, event) -> None: #Добавяне на посока в опашката
        if event.type != pygame.KEYDOWN:
            return

        if event.key in (pygame.K_w, pygame.K_UP):
            new = "NORTH"
        elif event.key in (pygame.K_a, pygame.K_LEFT):
            new = "WEST"
        elif event.key in (pygame.K_s, pygame.K_DOWN):
            new = "SOUTH"
        elif event.key in (pygame.K_d, pygame.K_RIGHT):
            new = "EAST"
        else:
            return

        if self.direction_queue and self.direction_queue[-1] == new:
            return

        self.direction_queue.append(new)

    def apply_next_direction(self) -> None: #Прилагане на следващата посока
        if not self.direction_queue:
            return
        if self.pixel_X % STEP == 0 and self.pixel_Y % STEP == 0: #Спазва се grid-a
            next_dir = self.direction_queue.popleft()
            if OPPOSITE[self.facing] != next_dir and self.facing != next_dir: #Да не тръгне назад
                self.facing = next_dir
            
                self.assets["DIR_SOUND"].play()

    def get_new_head(self) -> pygame.Rect: #Създаване на нова глава при нова итерация
        x, y = self.pixel_X, self.pixel_Y
        if self.facing == "NORTH":
            y -= self.speed_px
        elif self.facing == "WEST":
            x -= self.speed_px
        elif self.facing == "SOUTH":
            y += self.speed_px
        elif self.facing == "EAST":
            x += self.speed_px
        return pygame.Rect(x, y, STEP, STEP)
    
    def add_new_head(self, new_head) -> None: #Добавяне на новата глава към тялото
        self.rect.appendleft(new_head)
        self.head = new_head
        self.pixel_X = new_head.x
        self.pixel_Y = new_head.y
        self.grid_X = new_head.centerx // STEP
        self.grid_Y = new_head.centery // STEP

    def check_wall_collision(self, new_head, map) -> bool: #Помощна функция за колизия свързана с map-a
        topleft_x, topleft_y = new_head.topleft
        bottomright_x, bottomright_y = new_head.bottomright

        rows = len(map.borders_pixels) 
        cols = len(map.borders_pixels[0])
        if topleft_x < 0 or topleft_y < 0 or bottomright_x - 1 >= rows or bottomright_y - 1 >= cols:
            return False
        if not self.ghost_mode and (
            map.borders_pixels[topleft_x][topleft_y] == 1
            or map.borders_pixels[bottomright_x - 1][bottomright_y - 1] == 1
            ):
            return True
        return False
        
    def move_snake(self, map) -> bool: #Преместване на змията и проверки за всякакви колизии
        new_head = self.get_new_head()
        #Ако излезне от мап-а, излиза от другия край
        if new_head.x < 0:
            new_head.x = WIDTH - STEP
        elif new_head.x >= WIDTH - STEP + 1:
            new_head.x = 0

        if new_head.y < 0:
            new_head.y = HEIGHT - STEP
        elif new_head.y >= HEIGHT - STEP + 1:
            new_head.y = 0

        #Проверка за колизия с map-a
        if self.check_wall_collision(new_head, map):

            self.assets["DEAD_SOUND"].play()
            self.collided = True
            return False
        
        #Добавяне преместване на главата в новата позиция
        self.add_new_head(new_head)

        #Ако не е изядена ябълка наскоро, отрязваме от опашката
        if self.cycles_to_enlarge == 0:
            self.rect.pop()
        self.cycles_to_enlarge = max(0, self.cycles_to_enlarge - 1)

        #Проверка за колизия с тялото
        skip = int(STEP // self.speed_px * 2)
        if not self.ghost_mode and any(new_head.colliderect(seg) for seg in islice(self.rect, skip, None)):
            self.assets["DEAD_SOUND"].play()
            self.collided = True
            return False
        
        return True

    def remove_tail(self, num_of_segments) -> None: #Функция за отрязване на опашката при взет бонус
        MIN_SEGMENTS = 3

        segments_to_remove = min(num_of_segments, self.segments - MIN_SEGMENTS)
        if segments_to_remove <= 0:
            return

        rects_to_remove = segments_to_remove * self.segment_iterations
        for _ in range(rects_to_remove):
            self.rect.pop()

        self.segments -= segments_to_remove

    def eat_apple(self, game) -> None: #Промяна на параметри при изяждане на ябълка
        self.assets["EAT_SOUND"].play()
        self.segments += 1
        self.cycles_to_enlarge = STEP//self.speed_px
        game.score += 1
        self.apples_eaten += 1
        if game.speed < FPS_CAP and self.apples_eaten % 5 == 0:
            game.speed = min(FPS_CAP, game.speed + 5)

    def get_tongue_offset(self) -> tuple[int, int]: #Взимане на позиция на изплезения език, когато змията умре
        if self.facing == "NORTH":
            return (0, -STEP)
        if self.facing == "SOUTH":
            return (0, STEP)
        if self.facing == "WEST":
            return (-STEP, 0)
        if self.facing == "EAST":
            return (STEP, 0)
        else:
            return (0, 0)

    def draw(self, apple, SURFACE) -> None: #Рисуване на змията на екрана

        # Тяло
        for index, segment in enumerate(self.rect):
            color = self.color2 if index % 20 < 10 else self.color1
            pygame.draw.rect(SURFACE, color, segment)

        # Глава
        angle = {
            "NORTH": -90,
            "EAST": 180,
            "SOUTH": 90,
            "WEST": 0
        }[self.facing]

        head_rect = self.rect[0]

        dx = abs(self.grid_X - apple.grid_X) #Измерваме разстоянието от главата до ябълката на map-a
        dy = abs(self.grid_Y - apple.grid_Y)
        close_to_apple = dx <= 1 and dy <= 1 #Ако главата е близо до ябълка, ще нарисуваме отворена уста

        #Зареждане на изображенията
        if self.collided:
            head_img = self.assets["DEAD_IMG"]
        elif close_to_apple:
            head_img = self.assets["OPEN_IMG"]
        else:
            head_img = self.assets["HEAD_IMG"]

        #Ротация на изображението на главата според посоката и рисуване
        rotated_head = pygame.transform.rotate(head_img, angle)
        SURFACE.blit(rotated_head, head_rect)

        #Ако змията е умряла, рисуваме и езика
        if self.collided:
            off_x, off_y = self.get_tongue_offset()
            tongue_rect = head_rect.move(off_x, off_y)
            rotated_tongue = pygame.transform.rotate(self.assets["TONGUE_IMG"], angle)
            SURFACE.blit(rotated_tongue, tongue_rect)
