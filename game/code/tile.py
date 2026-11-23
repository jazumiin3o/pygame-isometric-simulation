from abc import abstractmethod

import pygame

from settings import TILE_OFFSET
from node import Node
from support import generate_tile_images

# class for sprites that don't move, i.e coins and tiles
class StaticObject(pygame.sprite.Sprite):
    def __init__(self, gridpos, camera, group):
        super().__init__(group)
        self.camera = camera
        self.gridpos = gridpos
        self.pos = self.camera.to_screen_coordinate(self.gridpos)
        self.setup()

    def update(self):
        self.pos = self.camera.to_screen_coordinate(self.gridpos)
        self.rect.midbottom = (int(self.pos.x), int(self.pos.y) - (48 if isinstance(self, Coin) else 0))

    @abstractmethod
    def setup(self):
        pass

class Cube(StaticObject):
    def __init__(self, gridpos, camera, group, mark=''):
        self.mark = mark
        super().__init__(gridpos, camera, group)

    def setup(self):
        self.node = Node(self.gridpos, self.mark)
        self.image = pygame.image.load(generate_tile_images(self.mark)).convert_alpha()
        self.rect = self.image.get_rect(center=self.pos)

class Coin(StaticObject):
    def __init__(self, gridpos, camera, group):
        super().__init__(gridpos, camera, group)

    def setup(self):
        from node import Node
        self.node = Node(self.gridpos)
        self.frames = [pygame.image.load(f'../graphics/coin/{i}.png').convert_alpha() for i in range(1, 5)]
        self.frame_index = 0
        self.image = self.frames[0]
        self.rect = self.image.get_rect(midbottom=(self.pos.x, self.pos.y - TILE_OFFSET))

    def update(self):
        self.pos = self.camera.to_screen_coordinate(self.gridpos)
        self.rect.midbottom = (int(self.pos.x), int(self.pos.y) - TILE_OFFSET)
        # advance animation
        self.frame_index = (self.frame_index + 0.1) % len(self.frames)
        self.image = self.frames[int(self.frame_index)]


