import drawly

WIDTH = 640
HEIGHT = 360

drawly.start("Game loop", dimensions=(WIDTH, HEIGHT))
drawly.set_speed(30)

x_pos = 26
y_pos = 26
radius = 25

x_dir = 14
y_dir = 8
move = 5

while True:
    if x_pos + radius >= WIDTH or x_pos - radius <= 0:
        x_dir *= -1
    if y_pos + radius >= HEIGHT or y_pos - radius <= 0:
        y_dir *= -1
    x_pos += x_dir
    y_pos += y_dir

    drawly.circle(x_pos, y_pos, radius)
    drawly.draw()