# settings.py - all game constants live here

# Window
WIDTH = 960
HEIGHT = 520
FPS = 60
MAX_DT = 0.05  # longest time step, so a freeze can't skip walls   <-- NEW
TITLE = "BLACKOUT - DAY 14"
# Colors
BACKGROUND_COLOR = (20, 20, 30)

# Player
PLAYER_START = (84, 84)  # map pixels
PLAYER_SIZE = 32
PLAYER_SPEED = 250  # pixels per second
PLAYER_COLOR = (100, 200, 100)

# Tile map
TILE_SIZE = 40
FLOOR_COLOR = (40, 44, 52)
WALL_COLOR = (90, 100, 115)
# Data drive
DRIVE_TILE = (35, 24)  # (column, row), bottom-right room
DRIVE_SIZE = 16
DRIVE_COLOR = (0, 220, 255)
# Extraction point
EXTRACTION_TILE = (2, 23)  # (column, row), bottom-left room
EXTRACTION_LOCKED_COLOR = (150, 60, 60)
EXTRACTION_OPEN_COLOR = (60, 200, 90)