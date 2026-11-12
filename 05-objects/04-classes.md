# Lecture: Classes, Objects, and games

**Class:** CS 1400
**Date:** Nov 12, 2026
**Modules:** 5.4 - 5.5

---
## Assignment review

- Change size of image

## Variable names

- Activation frame

## New concepts

Create a circle.
Change color based on mouse click

```python
pygame.mouse.get_pressed(num_buttons=3)

mouse_pos = pygame.mouse.get_pos()

pygame.draw.circle(screen, color, position, radius)
```

```python
if dist < radius:
    color = "blue"
else:
    color = "red"
```

## Balloon popper

- Initialize with 10 balloons
- Click = pop
- Game over
- Add balloons
  - pop-mode
  
```python
# Initialize
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)

# Erase
screen.fill("white")

# Draw circle
pygame.draw.circle(self.screen, self.color, self.position, self.radius)

# Mouse events
elif event.type == pygame.MOUSEBUTTONDOWN:
    mouse_pos = pygame.mouse.get_pos()
```

## Bounce House

```python
    for i in range(20):
        color = pygame.Color(randint(0, 255), randint(0, 255), randint(0, 255))
        radius = randint(10, 50)
        move = [randint(-20, 20), randint(-20, 20)]
        ball_list.append(Ball(screen, color, radius, move))
```

## Geminio

- Bounce hits wall creates new ball with some interesting stuff.

## With timer

```python
import time

start_time = time.time()

# Game over?
## Number of balls?
total_time = round(time.time() - start_time, 2)

text_font = pygame.font.SysFont("timesnewroman", 100).render("Total Time: " + str(total_time) + " seconds", True, "black")
screen.blit(text_font, [SCREEN_WIDTH // 2 - text_font.get_width() // 2, SCREEN_HEIGHT // 2])
```


## Refactor ski pong

