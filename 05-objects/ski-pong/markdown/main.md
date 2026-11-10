```python
import pygame
from position import screen_position
from paddles import setup_paddles, move_paddle
from ball import setup_ball, move_ball, initialize_ball
import constants

TITLE = "Ski Pong"

def main():
    # Standard Pygame Setup. Include for every pygame program
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()
    running = True
    
    paddles = setup_paddles()
    ball = setup_ball()
    table_top = pygame.image.load("images/table-sm.png")
    game_over = False
    game_over_msg = pygame.font.SysFont("timesnewroman", 100).render("Game Over", True, "black")

    pygame.mixer.music.load("sounds/music.mp3")
    pygame.mixer.music.set_volume(.5)
    pygame.mixer.music.play(-1)

    ping = pygame.mixer.Sound("sounds/boing.mp3")
    game_over_sound = pygame.mixer.Sound("sounds/game_over.mp3")
    
    while running:
        # Get Input/Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # User clicked the window's X button
                running = False
                
        if not game_over:
            # Update the Game State
            keys = pygame.key.get_pressed()
            if keys[pygame.K_DOWN]:
                move_paddle(paddles.right, 1)
            if keys[pygame.K_UP]:
                move_paddle(paddles.right, -1)
            if keys[pygame.K_s]:
                move_paddle(paddles.left, 1)
            if keys[pygame.K_w]:
                move_paddle(paddles.left, -1)

            move_ball(ball)

            # Check collisions
            # Top and bottom
            if (ball.bb_top >= constants.SCREEN_HEIGHT or ball.bb_bottom <= 0):
                ball.velocity[1] *= -1

            # Paddles
            if (ball.bb_left <= paddles.left.bb_right):
                if (ball.y <= paddles.left.bb_top and
                    ball.y >= paddles.left.bb_bottom):
                    ball.velocity[0] *= -1
                    pygame.mixer.Sound.play(ping)
                
            if (ball.bb_right >= paddles.right.bb_left):
                if (ball.y <= paddles.right.bb_top and
                    ball.y >= paddles.right.bb_bottom):
                    ball.velocity[0] *= -1
                    pygame.mixer.Sound.play(ping)

            if (ball.bb_right > constants.SCREEN_WIDTH or ball.bb_left < 0):
                game_over = True
                pygame.mixer.Sound.play(game_over_sound)
            
        else:
            pygame.mixer.music.stop()
            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE]:
                # Reset
                initialize_ball(ball)
                game_over = False
                pygame.mixer.music.play(-1)

        # Update/Redraw the display
        screen.fill("white")  # Filling the screen wipes out any previous screen content
        screen.blit(table_top, [0, 0])

        screen.blit(ball.image, screen_position(ball))
        screen.blit(paddles.left.image, screen_position(paddles.left))
        screen.blit(paddles.right.image, screen_position(paddles.right))

        if game_over:
            screen.blit(game_over_msg, [constants.SCREEN_WIDTH // 2 - game_over_msg.get_width() // 2, constants.SCREEN_HEIGHT // 2])

        pygame.display.flip()

        clock.tick(30)  # Max Frames Per Second is 30

    pygame.quit()

main()
```
