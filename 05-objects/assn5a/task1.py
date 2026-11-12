import pygame
from player import Player
from enemy import Enemy
from treasure import Treasure
from position import get_screen_pos, collide
import constants

SCREEN_WIDTH = 600  # Use constants here to be able to use in different places
SCREEN_HEIGHT = 600
CLOCK_TICK = 30
TITLE = "Collector"

def main():
    # Setup the pygame window and clock
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    ##########
    # Set up game media images, sounds
    ##########
    player = Player("images/ghost.png")
    enemy = Enemy("images/bomb.gif")
    treasures = []
    for i in range(constants.NUM_TREASURES):
        treasures.append(Treasure("images/goldCoin1.png"))

    boing = pygame.mixer.Sound("sounds/boing.mp3")
    boo = pygame.mixer.Sound("sounds/game_over.mp3")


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
                    
        ##########
        # Update state of components/data
        ##########
        #### Always Update ####

        

        #### Update if Game is Not Over ####
        if not game_over:
            keys = pygame.key.get_pressed()
            direction = [0, 0]
            if keys[pygame.K_UP]:
                direction[1] += -1
            if keys[pygame.K_DOWN]:
                direction[1] += 1
            if keys[pygame.K_RIGHT]:
                direction[0] += 1
            if keys[pygame.K_LEFT]:
                direction[0] -= 1
            player.move(direction)

            if enemy.x < enemy.width // 2 or enemy.x > constants.SCREEN_WIDTH - enemy.width // 2:
                pygame.mixer.Sound.play(boing)
                enemy.x_vel *= -1
            if enemy.y < enemy.height // 2 or enemy.y > constants.SCREEN_HEIGHT - enemy.height // 2:
                pygame.mixer.Sound.play(boing)
                enemy.y_vel *= -1
        
            enemy.move()
            if collide(player, enemy):
                pygame.mixer.Sound.play(boo)
                game_over = True
        #### Update if Game is Over ####
        else:
            pass

        ##########
        # Update Display
        ##########
        screen.fill("white")  # Filling the screen wipes out any previous screen content

        #### Always Display ####
        screen.blit(player.image, get_screen_pos(player))
        screen.blit(enemy.image, get_screen_pos(enemy))
        
        for treasure in treasures:
            screen.blit(treasure.image, get_screen_pos(treasure))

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
