from os import walk
import pygame

path = '../graphics/tiles/'

TILE_IMAGES = {'#':f'{path}pinkblock_glass.png',
          '*':f'{path}pinkblock.png',
               '&':f'{path}glass.png',
               '-':f'{path}transparent.png',
               '%':f'{path}special.png',
               'm':f'{path}bush.png',
               '$':f'{path}water.png',
               '~':f'{path}riverside_flowers.png',
               '+':f'{path}grass.png',
               '@':f'{path}wood.png',
               'T':f'{path}tree.png',
               '=':f'{path}path.png',
               '^':f'{path}lamp.png'}

def generate_tile_images(map_mark):
    for mark in TILE_IMAGES.keys():
        if mark == map_mark:
            return TILE_IMAGES[mark]
    raise Exception("Map Error: a mark in map.txt does not have an associated tile.")

def import_folder(path):
    surfs = []
    for _, __, img_files in walk(path):
        for image in img_files:
            full_path = path + '/' + image
            surf = pygame.image.load(full_path).convert_alpha()
            surfs.append(surf)
        
    return surfs