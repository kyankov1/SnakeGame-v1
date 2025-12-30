GRID_X, GRID_Y = 16, 16
STEP = 40
WIDTH, HEIGHT = GRID_X * STEP, GRID_Y * STEP
APP_WIDTH, APP_HEIGHT = WIDTH + 80, HEIGHT + 80
SPEED_PX = STEP // 10
FPS = 50
FPS_CAP = 120
FPS_LOW = 30
SNAKE_SIZE = 3
BONUS_RATE = 5

GRID_MAP = [[1 if (i + j) % 2 == 0 else 0 for i in range(GRID_X)] for j in range(GRID_Y)]

BORDERS_MAP = [[0 for _ in range(GRID_X)] for _ in range(GRID_Y)]

BORDERS_MAP = [[0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1],
               [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
               [1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
               [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
              ]
# Цветове
GREEN = (0, 200, 0)

MAP_COLOR1 = (50, 50, 50)
MAP_COLOR2 = (55, 55, 55)

BORDER_COLOR1 = (130, 130, 130)
BORDER_COLOR2 = (150, 150, 150)

SNAKE_COLOR = (0, 140, 0)
SNAKE_COLOR2 = (0, 120, 0)
BACKGROUND_COLOR = (0, 0, 0)
APPLE_COLOR = (255, 165, 0)

# Посоки и обратни посоки
DEFAULT_FACING = "EAST"
OPPOSITE = {
    "NORTH": "SOUTH",
    "SOUTH": "NORTH",
    "EAST": "WEST",
    "WEST": "EAST"
}
