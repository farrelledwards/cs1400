import pygame

WIDTH = 640
HEIGHT = 360

# Standard Pygame Setup. Include for every pygame program
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

x_pos = int(WIDTH / 2)
y_pos = int(HEIGHT / 2)
radius = 25

move = 3

pumpkin = pygame.image.load('pumpkin.png')

running = True

while running:
    # Get Input/Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # User clicked the window's X button
            running = False

    # Update the Game State
    keys = pygame.key.get_pressed()
    if keys[pygame.K_DOWN]:
        y_pos += move
    if keys[pygame.K_UP]:
        y_pos -= move
    if keys[pygame.K_RIGHT]:
        x_pos += move
    if keys[pygame.K_LEFT]:
        x_pos -= move

    # Update/Redraw the display
    screen.fill("white")  # Filling the screen wipes out any previous screen content
    screen.blit(pumpkin, [x_pos, y_pos])
    pygame.display.flip()

    clock.tick(30)  # Max Frames Per Second is 30

pygame.quit()
