from pygame.math import Vector2
# resolution

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_CENTER = Vector2(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
SCALE = 4

# base colours

BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)

SKYBLUE = (209,247,255)

# graphics

FPS = 60
RENDER_DISTANCE = 20

# player controls
MOVESPEED = 5
NPC_MOVESPEED = 2.5
NPC_ANGRY_MOVESPEED = 3
NPC_SIGHT = 25
NPC_ANGRY_SIGHT = 64

# directional movement
TILE_WIDTH = 64
TILE_HEIGHT = 32
TILE_OFFSET = 64

# show debug stuff (visible hitboxes, debug stats, etc)

DEBUG = False

#particular game info

NUM_COINS = 144