import pygame
import constants
import random
from position import update_bounding_box

class Treasure:
    def __init__(self, filename):
        self.image = pygame.image.load(filename)
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.x = self.width + random.random() * (constants.SCREEN_WIDTH - 2 * self.width)
        self.y = self.height + random.random() * (constants.SCREEN_HEIGHT - 2 * self.height)
        update_bounding_box(self)

