import pygame
import position

class Square:
    def __init__(self, color, x, y, side_len):
        self.color = color
        self.x = x
        self.y = y
        self.side_len = side_len
        self.flipped = False

    def draw(self, screen):
        screen_coord = position.flip_coordinates(self.x, self.y)
        rect = pygame.Rect(screen_coord[0] - self.side_len // 2, screen_coord[1] - self.side_len // 2, self.side_len, self.side_len)
        pygame.draw.rect(screen, self.color, rect)

    def did_hit(self, mouse_x, mouse_y):
        top = self.y + self.side_len // 2
        bottom = self.y - self.side_len // 2
        left = self.x - self.side_len // 2
        right = self.x + self.side_len // 2
        if mouse_x > left and mouse_x < right and mouse_y < top and mouse_y > bottom:
            return True
        return False

    def flip(self, color):
        if not self.flipped:
            self.flipped = True
            self.color = color

