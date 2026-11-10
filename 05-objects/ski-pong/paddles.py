import pygame
import constants
from position import update_bounding_box

# TODO:
#   Constrain paddles so they don't go off the screen

PADDLE_MOVE_DIST = 15

class Paddles:
    pass

class Paddle:
    pass

def setup_paddles():
    paddles = Paddles()

    paddles.left = setup_paddle("images/ski-left.png")
    paddles.left.x = 60
    paddles.left.y = constants.SCREEN_HEIGHT // 2
    update_bounding_box(paddles.left)

    paddles.right = setup_paddle("images/ski-right.png")
    paddles.right.x = constants.SCREEN_WIDTH - 60
    paddles.right.y = constants.SCREEN_HEIGHT // 2
    update_bounding_box(paddles.right)

    return paddles

def setup_paddle(filename):
    paddle = Paddle()
    paddle.image = pygame.image.load(filename)
    paddle.width = paddle.image.get_width()
    paddle.height = paddle.image.get_height()
    return paddle

def move_paddle(paddle, direction):
    paddle.y += PADDLE_MOVE_DIST * direction
    update_bounding_box(paddle)