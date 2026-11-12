import pygame
from position import update_bounding_box

PADDLE_MOVE_DIST = 15

class Paddle:
    def __init__(self, filename, x, y):
        self.image = pygame.image.load(filename)
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.x = x
        self.y = y
        update_bounding_box(self)

    def move(self, direction):
        self.y += PADDLE_MOVE_DIST * direction
        update_bounding_box(self)