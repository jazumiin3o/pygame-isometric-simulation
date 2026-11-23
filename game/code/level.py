import sys
import random
import pygame

from menu import create_win_screen
from player import Player
from grid import *
from map import Map
from node import Nodes
from NPC import Enemy
from debug import Debug
from settings import *

class Level:
    def __init__(self, display):
        # draw default display
        self.display_surface = display
        self.sprites, self.squares, self.coins = pygame.sprite.Group(), pygame.sprite.Group(), pygame.sprite.Group()
        self.camera = Camera()
        self.damage_cooldown = 0
        self.map_name = 'map.txt'
        self.keypress = None

    # initialise grid by loading the map file, then create node objects for each grid tile.
    def setup(self):
        from tile import Cube, Coin
        self.sprites.empty()
        self.squares.empty()
        self.coins.empty()

        # load map and create 2D array of nodes
        map_tiles = Map(self.map_name).load_map()
        self.nodes = Nodes(map_tiles, [1, 1])

        traversable = []
        for y, row in enumerate(self.nodes.nodes):
            for x, node in enumerate(row):
                Cube(Vector2(x, y), self.camera, self.squares, node.mark)
                if node.is_traversable:
                    traversable.append(Vector2(x, y))

        # initialise scattered coins on random traversable nodes
        coin_positions = random.sample(traversable, min(NUM_COINS, len(traversable))) # prevents an error if NUM_COINS > len(traversable)
        self.coinslist = [Coin(pos, self.camera, self.coins) for pos in coin_positions]

        # initialise character sprites
        self.player = Player(Vector2(23, 23), self.camera, self.nodes, self.sprites)
        self.evil = Enemy(Vector2(5, 5), self.camera, self.nodes, self.sprites)
        # check if player/enemies spawned on a valid node, if not move to a random traversable one
        for sprite in self.sprites:
            if type(sprite).__name__ != 'Hitbox' and (sprite.node == 'None' or not sprite.node.is_traversable):
                fallback = random.choice(traversable)
                sprite.gridpos = fallback
                sprite.update_node(self.nodes)
                print(f"Warning: {type(sprite).__name__} moved to ({fallback.x}, {fallback.y}) as original node is invalid")


    def draw_night_overlay(self):
        overlay = pygame.Surface((self.display_surface.get_width(), self.display_surface.get_height()), pygame.SRCALPHA)
        overlay.fill((0, 0, 40, 120))  # dark blue tint to make it appear like nighttime
        self.display_surface.blit(overlay, (0, 0))

    def draw(self):
        from character import Character
        from pathfinding import pathfinding
        from settings import RENDER_DISTANCE

        FADE_START = (RENDER_DISTANCE - 2) ** 2

        renderable = set(Nodes.get_radial_nodes(self.player, self.nodes, RENDER_DISTANCE))

        all_sprites = [s for s in self.sprites.sprites() + self.squares.sprites() + self.coins.sprites()
                       if type(s).__name__ != 'Hitbox' # hitboxes don't need to be drawn
                       and hasattr(s, 'node')
                       and s.node != 'None'
                       and s.node in renderable]

        # painter's algorithm draws farther sprites first to create layering.
        sorted_sprites = sorted(all_sprites, key=lambda s: round(s.gridpos.x) + round(s.gridpos.y) + (
            1 if isinstance(s, Character) else 0))

        for sprite in sorted_sprites:
            dist = pathfinding.get_distance(sprite.node, self.player.node)
            if dist > FADE_START:
                fade = 1 - (dist - FADE_START) / ((RENDER_DISTANCE)**2 - FADE_START)
                sprite.image.set_alpha(int(255 * fade))
            else:
                sprite.image.set_alpha(255)
            self.display_surface.blit(sprite.image, sprite.rect)

        if self.map_name == '../levels/forest_map.txt':
            self.draw_night_overlay()

    # part of the flowchart: <touched enemy?>, [wait 1s backoff time], and [lose 1 life]
    def check_collision(self, dt):
        # check if a collision with a coin has occurred, kill it and increment points
        if pygame.sprite.spritecollide(self.player.hitbox, self.coins, True):
            self.player.points += 1

        if self.damage_cooldown > 0:
            self.damage_cooldown -= dt
            return

        for sprite in self.sprites:
            if type(sprite).__name__ == 'Enemy' and self.player.hitbox.rect.colliderect(sprite.hitbox.rect):
                self.player.lives -= 1
                self.damage_cooldown = 1
                break

    # part of the flowchart: <are there any lives left?>
    def check_death(self, death_screen):
        if self.player.lives <= 0:
            death_screen.enable()
            death_screen.mainloop(self.display_surface)
            if not death_screen.is_enabled():
                return True
        return False

    # part of the flowchart: <reached end point?>
    def check_win(self, clock):
        # win condition is if player steps on a '%' node, which has a special tile
        if self.player.node != 'None' and self.player.node.mark == '%':
            win_screen = create_win_screen(self, clock)
            win_screen.mainloop(self.display_surface)
            return True
        return False

    def run(self, clock):
        from menu import create_pause_menu, create_death_screen
        from settings import DEBUG
        pause_menu = create_pause_menu(self, clock)
        death_screen = create_death_screen(self, clock)

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE: # part of flowchart: [listen for keytaps]
                        pause_menu.mainloop(self.display_surface)
                        return  # back to main menu, if the user chooses not to resume

            self.display_surface.fill(BLACK if self.map_name=='../levels/forest_map.txt' else SKYBLUE) # forest is set at night
            dt = clock.tick(FPS) / 1000

            self.camera.set_position(self.player.gridpos + Vector2(-3, -3)) # update camera to meet player's position
            self.draw()
            self.check_collision(dt)
            if self.check_death(death_screen) or self.check_win(clock):
                return  # back to main menu, after having left the death/win screen. it is ignored if the user selects 'retry'

            self.sprites.update(self.player, self.nodes, dt)
            self.squares.update()
            self.coins.update()

            if DEBUG:
                Debug(self.player.status, 10, 10)
                Debug(f'lives: {self.player.lives}', 10, 60)
                Debug(f'points: {self.player.points}', 10, 110)
                Debug(f"grid position: {round(self.player.gridpos, 1)}", 10, 160)
                Debug(f'enemy movement: {"NOT MOVING" if self.evil.direction == Vector2(0,0) else "MOVING"}', 10, 210)
                Debug(f"fps: {int(clock.get_fps())}", 10, 260)

            pygame.display.update()