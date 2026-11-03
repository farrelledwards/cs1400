import drawly

# Set up Drawly
drawly.start("Game Loop Demo")
drawly.set_speed(30)

# Starting State of objects
x_pos = 640
y_pos = 360
radius = 25

x_dir = 14
y_dir = 8

running = True

while running:
    # Update the State
    if x_pos + radius >= 1280 or x_pos - radius <= 0:
        x_dir = x_dir * -1

    if y_pos + radius >= 720 or y_pos - radius <= 0:
        y_dir = y_dir * -1

    x_pos += x_dir
    y_pos += y_dir

    drawly.circle(x_pos, y_pos, radius)

    # Update the display
    drawly.draw()


