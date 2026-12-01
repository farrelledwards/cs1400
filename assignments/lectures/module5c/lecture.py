# This is the pygame starter code that will be used going forward
import pygame
import constants
import random
from circle import Circle

CLOCK_TICK = 30
TITLE = "Window Name"

def main():
    # Setup the pygame window and clock
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    ##########
    # Set up game media images, sounds
    ##########

    ##########
    # Set up game data
    ##########
    circles = []
    for i in range(10):
        radius = random.randint(10, 40)
        x = radius + random.random() * (constants.SCREEN_WIDTH - radius * 2)
        y = radius + random.random() * (constants.SCREEN_HEIGHT - radius * 2)
        circles.append(Circle(x, y, radius, "red"))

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
                new_circles = []
                for circle in circles:
                    if not circle.click_is_inside(mouse_pos[0], mouse_pos[1]):
                        new_circles.append(circle)
                circles = new_circles

#        print(pygame.mouse.get_pressed())

        ##########
        # Update state of components/data
        ##########
        #### Always Update ####
#        for circle in circles:
#            circle.move()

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
        for circle in circles:
            pygame.draw.circle(screen, circle.color, [circle.x, circle.y], circle.radius)

        #### Display while Game is being played ####
        if not game_over:
            pass
        #### Display while Game is Over ####
        else:
            pass

        #### Draw changes the screen ####
        pygame.display.flip()

        ##########
        # Define the refresh rate of the screen
        ##########
        clock.tick(CLOCK_TICK)


main()