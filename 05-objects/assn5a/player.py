import pygame
import constants
from position import update_bounding_box, constrain

class Player:
    def __init__(self, filename):
        self.image = pygame.image.load(filename)
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.x = constants.SCREEN_WIDTH // 2
        self.y = constants.SCREEN_HEIGHT - self.height

    def move(self, direction):
        self.x += constants.PLAYER_SPEED * direction[0]
        self.y += constants.PLAYER_SPEED * direction[1]
        constrain(self)
        update_bounding_box(self)

