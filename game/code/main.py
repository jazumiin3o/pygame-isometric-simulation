import pygame
from menu import create_main_menu, create_settings_menu
from settings import *
from level import Level

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption('man bun simulator')
        self.clock = pygame.time.Clock()

        self.display_surface = pygame.display.get_surface()
        self.level = Level(self.display_surface)
        self.main_menu = create_main_menu(self.screen, self.level, self.clock)
        self.settings_menu = create_settings_menu(self.level)

    def play(self, level):
        level.setup()
        level.run(self.clock)

    def run(self):
        self.main_menu.mainloop(self.screen)

if __name__ == '__main__':
    game = Game()
    game.run()