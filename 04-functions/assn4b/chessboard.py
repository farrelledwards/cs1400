import drawly

def draw_chessboard(start_x, start_y, width = 250, height = 250):
    drawly.start()
    drawly.set_speed(10)
    draw_rectangle(start_x, start_y, width, height, True)
    draw_all_rectangles(start_x, start_y, width, height)
    drawly.done()

def draw_all_rectangles(start_x, start_y, width, height):
    delta_x = width / 8
    delta_y = height / 8
    x = start_x
    for i in range(8):
        y = start_y
        for j in range(8):
            draw_rectangle(x, y, delta_x, delta_y, (i+j) % 2 == 0)
            y += delta_y
        x += delta_x


def draw_rectangle(start_x, start_y, width, height, border = False):
    if border:
        drawly.polygon_begin(1)
    else:
        drawly.polygon_begin()

    x_offsets = [0, 1, 1, 0]
    y_offsets = [0, 0, 1, 1]
    for i in range(4):
        drawly.add_poly_point(start_x + x_offsets[i] * width,
                              start_y + y_offsets[i] * height)
    # drawly.add_poly_point(start_x, start_y)
    # drawly.add_poly_point(start_x + width, start_y)
    # drawly.add_poly_point(start_x + width, start_y + height)
    # drawly.add_poly_point(start_x, start_y + height)
    drawly.polygon_end()
    drawly.draw()
