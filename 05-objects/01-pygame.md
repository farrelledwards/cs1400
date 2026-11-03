# Lecture: pygame

**Class:** CS 1400
**Date:** Nov 3, 2026
**Modules:** 5.1, 5.2

---

## Animations (drawly)

- Setup
- Update
- Display

```python
import drawly

# Set up Drawly
drawly.start("Game Loop Demo")
drawly.set_speed(30)

# Starting State of objects
x_pos = 640
y_pos = 360
radius = 25

x_dir = 14
y_dir = 8

running = True

while running:
    # Update the State
    if x_pos + radius >= 1280 or x_pos - radius <= 0:
        x_dir = x_dir * -1

    if y_pos + radius >= 720 or y_pos - radius <= 0:
        y_dir = y_dir * -1

    x_pos += x_dir
    y_pos += y_dir

    drawly.circle(x_pos, y_pos, radius)

    # Update the display
    drawly.draw()
```

## Animations (pygame)

- Setup
- Update
  - Programmatic
  - User input
  - Wind
- Display

### Starter

```python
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
```

```python
    # Starting State of objects
    x_pos = 640
    y_pos = 360
    radius = 25

    x_dir = 14
    y_dir = 8

    #----------------------
    # Update the Game State
    if x_pos + radius >= 1280 or x_pos - radius <= 0:
        x_dir = x_dir * -1

    if y_pos + radius >= 720 or y_pos - radius <= 0:
        y_dir = y_dir * -1
        
    x_pos += x_dir
    y_pos += y_dir
    
    
    screen.fill("white")  # Filling the screen wipes out any previous screen content
    pygame.draw.circle(screen, "black", [x_pos, y_pos], radius)
    pygame.display.flip()
```

## Pygame documentation

- pygame.org


## Keyboard input

```python
    # Setup
    move = 5


    # Here's a link to the list of KEY_NAMES https://www.pygame.org/docs/ref/key.html
    keys = pygame.key.get_pressed()
    if keys[pygame.K_DOWN]:
        y_pos += move
    if keys[pygame.K_UP]:
        y_pos -= move
    if keys[pygame.K_LEFT]:
        x_pos -= move
    if keys[pygame.K_RIGHT]:
        x_pos += move
```

## Using images

```python
    pig = pygame.image.load("pig.png")

    screen.blit(pig, [x_pos, y_pos])
```

## Using SFX and music

```python
    # Create a sound effect
    boing = pygame.mixer.Sound("boing.mp3")

    # Create background music and start it
    pygame.mixer.music.load("music.mp3")
    pygame.mixer.music.set_volume(.5)
    pygame.mixer.music.play(-1) # -1 loops the music continuously
```

```python
        # Update the Game State
        if x_pos + radius >= 1280 or x_pos - radius <= 0:
            x_dir = x_dir * -1
            pygame.mixer.Sound.play(boing)

        if y_pos + radius >= 720 or y_pos - radius <= 0:
            y_dir = y_dir * -1
            pygame.mixer.Sound.play(boing)
```
