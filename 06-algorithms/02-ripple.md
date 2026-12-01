# Lecture: Ripple

**Class:** CS 1400
**Date:** Nov 19, 2026
**Modules:** 6.3

## square.py

```python
square_rect = pygame.Rect(150, 150, 100, 100)
pygame.draw.rect(screen, BLUE, square_rect)
```

## bubble.py

```python
import pygame

class Bubble:
    def __init__(self, screen, color, position, radius):
        self.screen = screen
        self.color = color
        self.position = position
        self.radius = radius
        self.can_ripple = True # Only let a bubble ripple once per click or we'll end up with an endless cycle

    def draw(self):
        pygame.draw.circle(self.screen, self.color, self.position, self.radius)

    # Check to see if this bubble was clicked
    def check_click(self, location):
        # see if location is inside the balloon
        dist = ((self.position[0] - location[0]) ** 2 + (self.position[1] - location[1]) ** 2) ** 0.5
        return dist < self.radius

    # Returns False if it has rippled so we don't get an endless cycle of rippling a bubble
    def ripple(self, color):
        if self.can_ripple:
            self.can_ripple = False
            self.color = color
            return True
        else:
            return False

    # Get ready for the next click
    def reset(self):
        self.can_ripple = True
```

## Random color

```python
next_color = pygame.color.Color(randint(0, 255), randint(0, 255), randint(0, 255))
```

## Radius, Rows, Columns

```python
radius = 10

row_count = SCREEN_WIDTH / (2 * radius)
```

```python
row_count = int(SCREEN_HEIGHT * 1.14) // (2 * radius)
column_count = SCREEN_WIDTH // (2 * radius)
```

Mouse down
```python
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
```

