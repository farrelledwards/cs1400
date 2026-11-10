```python
import pygame
from position import update_bounding_rect
import constants

PADDLE_MOVE_SPEED = 15

class Paddle:
    pass

class Paddles:
    pass

def setup_paddles():
    paddles = Paddles()
    paddles.left = make_paddle("images/ski-left.png")
    paddles.left.x = 20
    paddles.left.y = constants.SCREEN_HEIGHT // 2
    update_bounding_rect(paddles.left)
    
    paddles.right = make_paddle("images/ski-right.png")
    paddles.right.x = constants.SCREEN_WIDTH - 20
    paddles.right.y = constants.SCREEN_HEIGHT // 2
    update_bounding_rect(paddles.right)
    return paddles

def make_paddle(filename):
    paddle = Paddle()
    paddle.image = pygame.image.load(filename)
    paddle.width = paddle.image.get_width()
    paddle.height = paddle.image.get_height()
    return paddle

def move_paddle(paddle, direction):
    paddle.y += direction * PADDLE_MOVE_SPEED
    update_bounding_rect(paddle)
```
