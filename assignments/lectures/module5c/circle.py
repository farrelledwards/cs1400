import constants
import random

class Circle:
    def __init__(self, x, y, radius, color):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.x_vel = random.randint(5, 10)
        self.y_vel = random.randint(5, 10)
        if random.random() < 0.5:
            self.x_vel *= -1
        if random.random() < 0.5:
            self.y_vel *= -1

    def move(self):
        self.x += self.x_vel
        self.y += self.y_vel

    def click_is_inside(self, x, y):
        dist = ((x - self.x) ** 2 + (y - self.y) ** 2) ** 0.5
        if dist < self.radius:
            self.color = "blue"
            return True
        return False