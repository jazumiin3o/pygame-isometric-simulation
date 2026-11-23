import pygame.math
import random

from node import Nodes
from pathfinding import pathfinding
from character import *

# NPC class
class Enemy(Character):
    def __init__(self, pos, camera, nodes, group):
        super().__init__(pos, camera, nodes, group)
        self.status = 'southeast'
        self.image = pygame.image.load('../graphics/evil/evil_npc.png').convert_alpha()
        self.target = None
        self.is_angry = False

    def pathfind_to(self, node, nodes):
        # prevents A* being called on non-traversable nodes, which caused framerate issues
        if node == 'None' or not node.is_traversable or not self.node.is_traversable:
            return []
        return nodes.find_path(self.node, node)

    # chooses random target in radial distance to wander to
    def get_random_target(self, nodes, r=5):
        candidates = Nodes.get_radial_nodes(self, nodes, r)
        for candidate in candidates:
            if not candidate.is_traversable:
                candidates.remove(candidate)
        return random.choice(candidates) if candidates else None

    def move_along_path(self, target_node, nodes, dt):
        import settings
        if self.target is None:
            path = self.pathfind_to(target_node, nodes)
            if not path:
                self.direction = Vector2(0, 0)
                return
            self.target = Vector2(*(path[1] if len(path) > 1 else path[0]))

        diff = self.target - self.gridpos
        if abs(diff.x) > (settings.NPC_ANGRY_MOVESPEED if self.is_angry else settings.NPC_MOVESPEED)* dt:
            self.direction = Vector2(1 if diff.x > 0 else -1, 0)
        elif abs(diff.y) > (settings.NPC_ANGRY_MOVESPEED if self.is_angry else settings.NPC_MOVESPEED) * dt:
            self.direction = Vector2(0, 1 if diff.y > 0 else -1)
        else:
            self.gridpos = self.target
            self.target = None
            self.direction = Vector2(0, 0)

    def set_direction(self, sprite=None, nodes=None, dt=None):
        import settings
        in_range = pathfinding.get_distance(self.node, sprite.node) <= (settings.NPC_ANGRY_SIGHT if self.is_angry else settings.NPC_SIGHT)
        if in_range:
            if not self.is_angry:
                self.is_angry = True
                self.target = None
            self.move_along_path(sprite.node, nodes, dt)
        else:
            if self.is_angry:
                self.is_angry = False
                self.target = None
            if self.target is None:
                random_node = self.get_random_target(nodes)
                if random_node:
                    self.move_along_path(random_node, nodes, dt)
                else:
                    self.direction = Vector2(0, 0)
            else:
                self.move_along_path(self.target, nodes, dt)

    # separate from character.update as we have a special case for
    # when we cannot render it, and it cannot see us
    def update(self, sprite, nodes, dt):
        import settings
        from pathfinding import pathfinding

        in_render = pathfinding.get_distance(self.node, sprite.node) <= settings.RENDER_DISTANCE ** 2
        in_sight = (pathfinding.get_distance(self.node, sprite.node) <= settings.NPC_SIGHT ** 2)

        if not in_render and not in_sight:
            # too far to see us or render, so stop completely
            self.direction = Vector2(0, 0)
            self.is_angry = False
            self.target = None
            return

        self.set_direction(sprite, nodes, dt)
        self.update_status()
        self.update_node(nodes)
        self.animate()
        self.move(nodes, dt)