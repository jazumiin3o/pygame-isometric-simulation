from settings import *
from pygame.math import Vector2

x_i = 1
y_i = 0.5
x_j = -1
y_j = 0.5

w, h = 80,80

def invert_matrix(a, b, c, d):
    det = 1 / (a * d - b * c)

    temp_a = a
    a = det * d
    b = det * -b
    c = det * -c
    d = det * temp_a

    return a, b, c, d


class Camera:
    def __init__(self, gridpos=Vector2(0,0)):
        self.gridpos = gridpos

    def to_screen_coordinate(self, gridpos):
        relative = Vector2(gridpos) - self.gridpos
        x = w * 0.5 * (x_i * relative.x + x_j * relative.y)
        y = h * 0.5 * (y_i * relative.x + y_j * relative.y)

        return Vector2(x, y) + SCREEN_CENTER

    def to_grid_coordinate(self, screenpos):
        p = Vector2(screenpos) - SCREEN_CENTER

        a = w * 0.5 * x_i
        b = w * 0.5 * x_j
        c = h * 0.5 * y_i
        d = h * 0.5 * y_j
        inv = invert_matrix(a, b, c, d)
        relative_x = (1 / w) * (p.x * inv[0] + p.y * inv[1])
        relative_y = (1 / h) * (p.x * inv[2] + p.y * inv[3])

        return Vector2(relative_x, relative_y) + self.gridpos

    def move(self, dx=0, dy=0):
        self.gridpos += Vector2(dx, dy)

    def set_position(self, gridpos):
        self.gridpos = Vector2(gridpos)