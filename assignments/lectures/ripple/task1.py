# This is the pygame starter code that will be used going forward
import pygame
from square import Square
import constants
import position
from random import randint

CLOCK_TICK = 30
TITLE = "Ripple"

def main():
    # Setup the pygame window and clock
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    ##########
    # Set up game media images, sounds
    ##########
    next_color = "blue"
    rippling = False
    total_flipped = 0
    to_flip = []
    num_rows = constants.SCREEN_HEIGHT // constants.SIDE_LEN
    num_cols = constants.SCREEN_WIDTH // constants.SIDE_LEN

    squares = []
    for row in range(num_rows):
        row_squares = []
        for col in range(num_cols):
            row_squares.append(Square(next_color,
                                      col * constants.SIDE_LEN + constants.SIDE_LEN // 2 + 2 * col,
                                      row * constants.SIDE_LEN + constants.SIDE_LEN // 2 + 2 * row,
                                      constants.SIDE_LEN))
        squares.append(row_squares)

    ##########
    # Set up game data
    ##########

    ##########
    # Game Loop
    ##########
    game_over = False
    running = True
    while running:
        ##########
        # Get Input/Events
        ##########
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # User clicked the window's X button
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and game_over:
                    ### Do Stuff to Reset Game ###
                    game_over = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                world_mouse = position.flip_coordinates(mouse_pos[0], mouse_pos[1])

                for i in range(num_rows):
                    for j in range(num_cols):
                        square = squares[i][j]
                        if square.did_hit(world_mouse[0], world_mouse[1]):
                            next_color = pygame.color.Color(randint(0, 255), randint(0, 255), randint(0, 255))
                            rippling = True
                            total_flipped = 0
                            to_flip.append((i, j))

        ##########
        # Update state of components/data
        ##########
        #### Always Update ####
        if rippling:
            next_flip = []
            offsets = [(-1, 0), (1, 0), (0, 1), (0, -1)]
            for (i, j) in to_flip:
                if not squares[i][j].flipped:
                    squares[i][j].flip(next_color)
                    total_flipped += 1
                    for offset in offsets:
                        neighbor_i = i + offset[0]
                        neighbor_j = j + offset[1]
                        if (neighbor_i >= 0 and neighbor_i < num_rows and
                            neighbor_j >= 0 and neighbor_j < num_cols and
                            not squares[neighbor_i][neighbor_j].flipped):
                            next_flip.append((neighbor_i, neighbor_j))
            to_flip = next_flip

            if total_flipped == num_cols * num_rows:
                rippling = False
                for row in squares:
                    for square in row:
                        square.flipped = False

        #### Update if Game is Not Over ####
        if not game_over:
            ### In this block of code game_over = True will happen ###
            pass
        #### Update if Game is Over ####
        else:
            pass

        ##########
        # Update Display
        ##########
        screen.fill("white")

        for row in squares:
            for sq in row:
                sq.draw(screen)

        #### Draw changes the screen ####
        pygame.display.flip()

        ##########
        # Define the refresh rate of the screen
        ##########
        clock.tick(CLOCK_TICK)


main()