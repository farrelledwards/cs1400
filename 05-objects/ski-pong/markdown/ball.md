```python
import pygame
from position import update_bounding_rect
import constants


class Ball:
    pass

def setup_ball():
    ball = Ball()
    ball.image = pygame.image.load("images/pumpkin.png")
    initialize_ball(ball)
    return ball

def initialize_ball(ball):
    ball.width = ball.image.get_width()
    ball.height = ball.image.get_height()
    ball.velocity = [14, 6]
    ball.x = constants.SCREEN_WIDTH // 2
    ball.y = constants.SCREEN_HEIGHT // 2

def move_ball(ball):
    ball.x += ball.velocity[0]
    ball.y += ball.velocity[1]
    update_bounding_rect(ball)
```
