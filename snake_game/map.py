
import pygame
from snake_game.settings import WIDTH, HEIGHT, STEP, GRID_MAP, BORDERS_MAP, FREE_TILES, MAP_COLOR1, MAP_COLOR2, BORDER_COLOR1, BORDER_COLOR2

def grid_to_pixels(matrix_grid) -> list[list[int]]: #От map подаден като grid към map като пиксели
    rows = len(matrix_grid)
    cols = len(matrix_grid[0])

    pixel_rows = rows * STEP
    pixel_cols = cols * STEP

    matrix_pixels = [[0 for _ in range(pixel_cols)] for _ in range(pixel_rows)]

    for i in range(rows):
        for j in range(cols):
            value = matrix_grid[j][i]
            for k in range(STEP):
                for l in range(STEP):
                    x = i * STEP + k
                    y = j * STEP + l
                    matrix_pixels[x][y] = value

    return matrix_pixels

class Map:
    def __init__(self) -> None:
        #Размери
        self.width = WIDTH
        self.height = HEIGHT
        #Големина на квадратче от мапа
        self.step = STEP
        #Самият мап
        self.matrix_grid = GRID_MAP
        self.matrix_pixels = grid_to_pixels(self.matrix_grid)
        #Стени
        self.borders_grid= BORDERS_MAP
        self.borders_pixels = grid_to_pixels(self.borders_grid)

        self.free_tiles = FREE_TILES
    
    def draw(self, SURFACE) -> None:
        rows = len(self.matrix_grid)
        cols = len(self.matrix_grid[0])

        for i in range(rows):
            for j in range(cols):
                x = j * STEP
                y = i * STEP

                if self.matrix_grid[i][j] == 0:
                    pygame.draw.rect(SURFACE, MAP_COLOR1, pygame.Rect(x, y, STEP, STEP))
                else:
                    pygame.draw.rect(SURFACE, MAP_COLOR2, pygame.Rect(x, y, STEP, STEP))

                if self.borders_grid[i][j] == 1:
                    if self.matrix_grid[i][j] == 0:
                        pygame.draw.rect(SURFACE, BORDER_COLOR1, pygame.Rect(x, y, STEP, STEP))
                    else:
                        pygame.draw.rect(SURFACE, BORDER_COLOR2, pygame.Rect(x, y, STEP, STEP))