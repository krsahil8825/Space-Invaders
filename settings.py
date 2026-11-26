import pygame

# Screen
WIDTH, HEIGHT = 800, 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (200, 0, 0)
DARK_RED = (150, 0, 0)
GRAY = (40, 40, 40)

# Player
PLAYER_START_X = 370
PLAYER_START_Y = 480
PLAYER_SPEED = 6

# Bullet
BULLET_SPEED = 15
FIRE_COOLDOWN_MS = 200

# Enemy defaults
ENEMY_START_COUNT = 6
ENEMY_DROP = 40
ENEMY_BASE_SPEED = 4.0
ENEMY_MAX_SPEED = 20.0

# Levels
LEVEL_UP_SCORE = 10

# Pygame initialization helpers
pygame.font.init()