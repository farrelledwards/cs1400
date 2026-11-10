# Lecture: ski pong

**Class:** CS 1400
**Date:** Nov 5, 2026
**Modules:** 5.2

---
## Plan
- Pull in starter
  - main.py
  - create main function
- **Title**
- **Background** (width, height)
  - constants
- **Ball**
  - ball.py
  - position.py
  - Update
- **Paddles**
  - paddles.py
  - Update
- Ball collisions
  - Bounding box
  - With walls
  - With paddles
- Game over
- Music
- SFX
- Restart

## Title

```python
TITLE = "Ski Pong"

pygame.display.set_caption(TITLE)

```

## Images

```python
    table_top = pygame.image.load("images/table-sm.png")
    ball.image = pygame.image.load("images/pumpkin.png")

    screen.blit(table_top, [0, 0])
    screen.blit(ball.image, screen_position(ball))
```

## Keyboard input

```python

    # Here's a link to the list of KEY_NAMES https://www.pygame.org/docs/ref/key.html
    keys = pygame.key.get_pressed()
    if keys[pygame.K_DOWN]:
        y_pos += move

    # pygame.K_UP, K_LEFT, K_RIGHT, K_SPACE, K_s, K_w
```

## Text

```python
    game_over_msg = pygame.font.SysFont("timesnewroman", 100).render("Game Over", True, "black")

    #----------------------------
    screen.blit(game_over_msg, [x, y])
```


## Using SFX and music

```python
    # Create a sound effect
    boing = pygame.mixer.Sound("boing.mp3")

    # Create background music and start it
    pygame.mixer.music.load("music.mp3")
    pygame.mixer.music.set_volume(.5)
    pygame.mixer.music.play(-1) # -1 loops the music continuously

    #-----------------------
    pygame.mixer.Sound.play(boing)
```
