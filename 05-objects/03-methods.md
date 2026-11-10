# Lecture: Methods & Constructors

**Class:** CS 1400
**Date:** Nov 10, 2026
**Modules:** 5.3

---
## Plan
- Illustrate old way of using classes / objects
  - Draw on board
  - **Why do we use them**
  - Encapsulate data
- Initialization
- **Access with `self`**
- We can also encapsulate functionality
  - `num_list.append(5)`

- Variable types
  - Global
  - Local
  - Instance



## Old way

```python
names = ["Farrell", "Alice", "Joe"]
pets = ["Pepper", "Fido", "Rover"]
favorite_foods = ["Pizza", "Asparagus", "Water"]
gpa = ...
scores = ...
```

Or

```python
names.append("Farrell")
pets.append("Pepper")
favorite_foods.append("Pizza")

print(names[0] + "'s favorite food is " + favorite_food[0] + ". And the pet name is " + pets[0])
```

## Old way of doing classes

```python
class Student:
    pass
    
person = Student()
person.name = "Farrell"
person.pet = "Pepper"
person.favorite_food = "Pizza"
person.gpa = 5.22
person.scores = [256, 66, 33, 22]

person1 = Student()
person1.name = "Alice"
person1.pet = "Fido"
person1.favorite_food = "Asparagus"

print(person.name + "'s favorite food is " + person.favorite_food + ". And the pet name is " + person.pet)

```

## Another way to initialize

- Objects can have:
  - variables assigned to them.
  - functions encapsulated by them (often called methods)
  
```python
class Student:
    def __init__(self, name, pet, favorite_food, gpa, scores):
        self.name = name
        self.gpa = gpa
        ...

s1 = Student("Ada", "Fido", "Pizza", 3.9, [])
s2 = Student("Grace", 4.0, ...)

print(s1.name, s1.gpa)    # Ada 3.9
print(s2.name, s2.gpa)    # Grace 4.0
```

Change a variable

```python
s1.gpa = 4.0
print(s1.name, s1.gpa)
```

## Default values
```python
class Student:
    def __init__(self, name, pet, favorite_food, gpa = 0.0, scores = []):
        self.name = name
        self.gpa = gpa
        ...
```

## Functionality

```python
class Student:
    def describe(self):
        return f"{self.name} has a {self.gpa:.2f} GPA"

    def add_course_grade(self, grade_points):
        total = self.gpa * self.courses + grade_points
        self.courses += 1
        self.gpa = total / self.courses
```

## Paddle
  
### Access with `self`

```python

class Paddle:
    def move(direction):
        self.y += PADDLE_MOVE_DIST * direction
        update_bounding_box(self)
```

---
## Constructors

- Go back to Paddles

```python
class Paddle:
    def setup_paddle(filename):
        self.image = pygame.image.load(filename)
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        
paddle = Paddle()
paddle.setup_paddle(filename)
```


## Bugs

```python
class Counter:
    def __init__(self):
        count = 0

    def increment(self):
        self.count += 1

c = Counter()
c.increment()
```
