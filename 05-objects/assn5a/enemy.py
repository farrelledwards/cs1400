import pygame
import constants
import random
from position import update_bounding_box

class Enemy:
    def __init__(self, filename):
        self.image = pygame.image.load(filename)
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.x = constants.SCREEN_WIDTH // 2
        self.y = constants.SCREEN_HEIGHT // 2
        self.x_vel = constants.ENEMY_VELOCITY[0]
        if random.random() < 0.5:
            self.x_vel *= -1
        self.y_vel = constants.ENEMY_VELOCITY[1]
        if random.random() < 0.5:
            self.y_vel *= -1

    def move(self):
        self.x += self.x_vel
        self.y += self.y_vel
        update_bounding_box(self)

