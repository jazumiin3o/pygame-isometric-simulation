import pygame
from settings import *
pygame.font.init()
font = pygame.font.Font('../graphics/fonts/AsepriteFont.ttf', 50)

def Debug(stuff, x=10, y=10):
    surface = pygame.display.get_surface()
    debug_text = font.render(str(stuff), True, BLACK)
    debug_rect = debug_text.get_rect(topleft=(x, y))
    # draw pink background behind text
    bg_rect = debug_rect.inflate(8, 4)
    pygame.draw.rect(surface, (255, 105, 180), bg_rect)
    surface.blit(debug_text, debug_rect)