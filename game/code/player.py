import pygame.math
from character import *
from grid import *

# input key dictionary
INPUTS= {
    pygame.K_UP: Vector2(0, -1),   # up-left screen
    pygame.K_DOWN: Vector2(0, 1),   # down-right screen
    pygame.K_LEFT: Vector2(-1, 0),   # down-left screen
    pygame.K_RIGHT: Vector2(1, 0),    # up-right screen
}
 # controllable player class
class Player(Character):
    def __init__(self, pos, camera, nodes, group):
        super().__init__(pos, camera, nodes, group)
        self.reset_lives()
        self.reset_points()

    # set cardinal direction based on inputs (as there are only four, the player is limited to manhattan distance).
    def set_direction(self, sprite=None, nodes=None, dt=None):
        self.direction = Vector2(0, 0)

        keys = pygame.key.get_pressed()
        for key, vec in INPUTS.items():
            if keys[key]:
                self.direction = vec

    def reset_lives(self):
        self.lives = 3
    def reset_points(self):
        self.points = 0

    def animate(self):
        animation = self.animations[self.status[:9]]
        # make animation faster when not idle, to create "running" effect
        self.frame_index = (self.frame_index + (0.025 if "idle" in self.status else 0.1)) % len(animation)
        image = animation[int(self.frame_index)]
        self.image = pygame.transform.scale(image, (image.get_width() * SCALE, image.get_height() * SCALE))