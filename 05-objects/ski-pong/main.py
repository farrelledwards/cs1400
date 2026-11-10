import pygame
import constants
from paddles import setup_paddles, move_paddle
from position import get_screen_pos
from ball import setup_ball, move_ball

TITLE = "Ski Pong"

def main():
    # Standard Pygame Setup. Include for every pygame program
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    paddles = setup_paddles()
    ball = setup_ball()

    # Music and SFX
    boing = pygame.mixer.Sound("sounds/boing.mp3")
    game_over_sfx = pygame.mixer.Sound("sounds/game_over.mp3")
    game_music = pygame.mixer.music.load("sounds/music.mp3")
    pygame.mixer.music.set_volume(.5)
    pygame.mixer.music.play(-1)

    # Game over text
    game_over_msg = pygame.font.SysFont("timesnewroman", 100).render("Game Over", True, "black")

    table_top = pygame.image.load("images/table-top.png")

    game_over = False
    running = True
    while running:
        # Get Input/Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # User clicked the window's X button
                running = False

        if not game_over:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_UP]:
                move_paddle(paddles.right, -1)
            if keys[pygame.K_DOWN]:
                move_paddle(paddles.right, 1)
            if keys[pygame.K_w]:
                move_paddle(paddles.left, -1)
            if keys[pygame.K_s]:
                move_paddle(paddles.left, 1)

            # Update the Game State
            move_ball(ball)

            # Collisions
            #if ball.bb_left < 0 or ball.bb_right > constants.SCREEN_WIDTH:
            #    ball.x_vel *= -1
            if ball.bb_bottom < 0 or ball.bb_top > constants.SCREEN_HEIGHT:
                ball.y_vel *= -1

            if (ball.bb_left <= paddles.left.bb_right and
                ball.y <= paddles.left.bb_top and
                ball.y >= paddles.left.bb_bottom):
                pygame.mixer.Sound.play(boing)
                ball.x_vel *= -1

            if (ball.bb_right >= paddles.right.bb_left and
                ball.y <= paddles.right.bb_top and
                ball.y >= paddles.right.bb_bottom):
                pygame.mixer.Sound.play(boing)
                ball.x_vel *= -1

            # Game over conditions
            if (ball.bb_right <= 0 or ball.bb_left >= constants.SCREEN_WIDTH):
                pygame.mixer.Sound.play(game_over_sfx)
                pygame.mixer.music.stop()
                game_over = True

        else:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE]:
                game_over = False
                pygame.mixer.music.play(-1)
                ball.x = constants.SCREEN_WIDTH // 2
                ball.y = constants.SCREEN_HEIGHT // 2

        # Update/Redraw the display
        screen.fill("white")  # Filling the screen wipes out any previous screen content
        screen.blit(table_top, [0,0])
        screen.blit(paddles.left.image, get_screen_pos(paddles.left))
        screen.blit(paddles.right.image, get_screen_pos(paddles.right))
        screen.blit(ball.image, get_screen_pos(ball))
        if game_over:
            screen.blit(game_over_msg, [constants.SCREEN_WIDTH // 2 - game_over_msg.get_width() // 2, constants.SCREEN_HEIGHT // 2])
        pygame.display.flip()

        clock.tick(30)  # Max Frames Per Second is 30

    pygame.quit()

main()