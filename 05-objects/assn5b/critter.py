import pygame

class Critter:
    def __init__(self, surface, type, filename):
        self.surface = surface
        self.type = type
        self.image = pygame.image.load(filename)

    def draw(self):
        pass

    def move_critter(self):
        pass

    def check_bounce(self):
        pass

    def did_get(self):
        pass