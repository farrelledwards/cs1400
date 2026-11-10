import pygame
import constants
from position import update_bounding_box

class Ball:
    pass


def setup_ball():
    ball = Ball()
    ball.image = pygame.image.load("images/plasma-orb-sm.png")
    ball.width = ball.image.get_width()
    ball.height = ball.image.get_height()
    ball.x = constants.SCREEN_WIDTH // 2
    ball.y = constants.SCREEN_HEIGHT // 2
    ball.x_vel = 14
    ball.y_vel = 6
    return ball

def move_ball(ball):
    ball.x += ball.x_vel
    ball.y += ball.y_vel
    update_bounding_box(ball)