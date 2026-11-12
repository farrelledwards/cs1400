import pygame
import constants
from paddle import Paddle
from position import update_bounding_box

# TODO:
#   Constrain paddles so they don't go off the screen


class Paddles:
    pass


def setup_paddles():
    paddles = Paddles()

    paddles.left = Paddle("images/ski-left.png", 60, constants.SCREEN_HEIGHT // 2)
    paddles.right = Paddle("images/ski-right.png", constants.SCREEN_WIDTH - 60, constants.SCREEN_HEIGHT // 2)

    return paddles

