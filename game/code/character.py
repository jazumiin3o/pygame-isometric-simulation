from settings import *
from support import *
from abc import abstractmethod
from pygame.math import Vector2

class Hitbox(pygame.sprite.Sprite): # composition - a hitbox cannot exist without a sprite.
    def __init__(self, pos, surface, group):
        super().__init__(group)
        self.pos = pos
        w, h = surface.get_width()*0.6, surface.get_height()*0.3
        self.image = pygame.Surface((w, h), pygame.SRCALPHA).convert_alpha()
        self.image.fill((0,255,0,100))# just so the hitbox doesn't show up, for final argument let us put '100 if DEBUG else 1'
        self.rect = self.image.get_rect(midbottom = self.pos, height = surface.get_height()*0.5, width = surface.get_width()*0.7)

    def move(self, new_x, new_y):
        self.pos = new_x, new_y
        self.rect.midbottom = (new_x, new_y)


class Character(pygame.sprite.Sprite):
    def __init__(self, gridpos, camera, nodes, group):
        super().__init__(group)

        # setup general attributes
        self.group, self.camera, self.status = (
            group,
            camera,
            'southwest_idle'
        )
        # setup position-related attributes
        self.gridpos, self.pos, self.direction = (
            gridpos,
            camera.to_screen_coordinate(gridpos),
            Vector2(0,0),
        )

        # setup
        self.update_node(nodes)
        self.import_assets()
        self.frame_index = 0
        image = self.animations[(self.status[:9])][self.frame_index] # change 'down_idle' to self.status later, change "0" to a frame index
        self.image = pygame.transform.scale(image, (image.get_width() * SCALE, image.get_height() * SCALE))

        # initialise hitbox (uses composition)
        self.rect = self.image.get_rect(midbottom=self.pos)
        self.hitbox = Hitbox(self.pos, self.image, self.group)

    # get the correct sprite images from the graphics folder.
    def import_assets(self):
        babe = {'southwest',
                'southeast',
                'northwest',
                'northeast',
                'southwest_idle',
                'northwest_idle',
                'southeast_idle',
                'northeast_idle'}

        self.animations = {anim: [] for anim in babe}

        for animation in self.animations.keys():
            path = '../graphics/' + 'player' + '/' + animation
            self.animations[animation] = import_folder(path)

    @abstractmethod
    def animate(self):
        pass
    @abstractmethod
    def set_direction(self, sprite=None, nodes=None, dt=None):
        pass

    # set direction and movement status, so the game knows which sprite image array to use.
    def update_status(self):
        match (self.direction.x, self.direction.y):
            case (0,1):
                self.status = 'southwest'
            case (0,-1):
                self.status = 'northeast'
            case (1,0):
                self.status = 'southeast'
            case (-1,0):
                self.status = 'northwest'
            case _:
                if 'idle' not in self.status:
                    self.status += '_idle'

    # update node to correspond to gridpos
    def update_node(self, nodes):
        try:
            self.node = nodes.nodes[round(self.gridpos.y)][round(self.gridpos.x)]
        except:
            self.node = 'None'

    def move(self, nodes, dt):
        import settings
        next_gridpos = self.gridpos + self.direction * MOVESPEED * dt
        next_x, next_y = round(next_gridpos.x), round(next_gridpos.y)

        # wall collision management (for players only, as enemies avoid anyway)
        if 0 <= next_y < len(nodes.nodes) and 0 <= next_x < len(nodes.nodes[0]) and type(self).__name__ == 'Player':
            if nodes.nodes[next_y][next_x].is_traversable: # only move into a tile if it is traversable. much nicer than rect/mask collisions and prevents getting stuck.
                self.gridpos += self.direction * MOVESPEED * dt
        else:
            self.gridpos += self.direction * (settings.NPC_ANGRY_MOVESPEED if self.is_angry else settings.NPC_MOVESPEED) * dt

        # set screen position to be relative to camera position
        self.pos = self.camera.to_screen_coordinate(self.gridpos)

        # move sprite image, make sure it doesn't clip behind cubes
        self.rect.midbottom = (int(self.pos.x), int(self.pos.y) - TILE_OFFSET)
        self.hitbox.move(int(self.pos.x), int(self.pos.y) - TILE_OFFSET)

    def update(self, sprite, nodes, dt):
        self.set_direction(sprite, nodes, dt)
        self.update_status()
        self.update_node(nodes)
        self.animate()
        self.move(nodes, dt)