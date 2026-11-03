import drawly
import math
from random import randint, random

WIDTH = 500
HEIGHT = 500

def setup():
    drawly.start("Patterns", dimensions=(WIDTH, HEIGHT), terminal=True)
    drawly.set_speed(10)
    drawly.draw()

def reset():
    drawly.redraw()

def done():
    drawly.done()

def draw_rectangle_pattern(center_x, center_y, offset, height, width, count, rotation):
    pass

def draw_circle_pattern(center_x, center_y, offset, radius, count):
    for i in range(1, count):
        set_random_color()
        center_offset = get_distance_point(offset, 360 / (i / count))
        drawly.circle(center_x + center_offset[0],
                      center_y + center_offset[1],
                      radius)
    drawly.draw()

def draw_super_pattern(num):
    pass

def set_random_color():
    val = randint(1, 4)
    if val == 1:
        drawly.set_color("blue")
    elif val == 2:
        drawly.set_color("orange")
    elif val == 3:
        drawly.set_color("green")
    else:
        drawly.set_color("black")
        
def get_distance_point(distance, angle):
    x_pos = distance * math.cos(math.radians(angle))
    y_pos = distance * math.sin(math.radians(angle))
    return [x_pos, y_pos]
