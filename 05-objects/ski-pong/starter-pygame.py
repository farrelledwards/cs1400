import pygame

# Standard Pygame Setup. Include for every pygame program
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

while running:
    # Get Input/Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # User clicked the window's X button
            running = False

    # Update the Game State


    # Update/Redraw the display
    screen.fill("white")  # Filling the screen wipes out any previous screen content

    pygame.display.flip()

    clock.tick(30)  # Max Frames Per Second is 30

pygame.quit()
