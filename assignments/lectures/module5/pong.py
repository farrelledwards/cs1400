import pygame

WIDTH = 640
HEIGHT = 360

# Standard Pygame Setup. Include for every pygame program
pygame.init()
screen = pygame.display.set_mode((WIDTH+150, HEIGHT+150))
clock = pygame.time.Clock()

x_pos = 26
y_pos = 26
radius = 25

x_dir = 14
y_dir = 8
move = 5
pumpkin = pygame.image.load('pumpkin.png')
ping = pygame.mixer.Sound('boing.mp3')

pygame.mixer.music.load('music.mp3')
pygame.mixer.music.set_volume(.5)
pygame.mixer.music.play(loops=-1)

running = True

while running:
    # Get Input/Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # User clicked the window's X button
            running = False

    # Update the Game State
    if x_pos + radius >= WIDTH or x_pos - radius <= 0:
        pygame.mixer.Sound.play(ping)
        x_dir *= -1
    if y_pos + radius >= HEIGHT or y_pos - radius <= 0:
        y_dir *= -1
        pygame.mixer.Sound.play(ping)
    x_pos += x_dir
    y_pos += y_dir

    # Update/Redraw the display
    screen.fill("white")  # Filling the screen wipes out any previous screen content
    screen.blit(pumpkin, [x_pos, y_pos])
    pygame.display.flip()

    clock.tick(30)  # Max Frames Per Second is 30

pygame.quit()
