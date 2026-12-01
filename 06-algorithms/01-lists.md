# Lecture: Lists

**Class:** CS 1400
**Date:** Nov 17, 2026
**Modules:** 6.1, 6.2


## Split

```python
"STring".split()
```

## Shuffle

```python
random.shuffle(list)
```

## List operators

### Slice

```python
list[2:5]
```

### Concatenation

```python
new_list = list1 + list2

# vs

new_list = list1
```

### List as map

```python
def main():
    MONTHS = ["January",
              "February",
              "March",
              "April",
              "May",
              "June",
              "July",
              "August",
              "September",
              "October",
              "November",
              "December"]

    date = input("Enter your birthday: ").split("/")
    birthday = []
    for i in date:
        birthday.append(int(i))

    print("Your birthday is in " + MONTHS[birthday[0] - 1])
```

### Remove

`list.remove`


## 2D Lists Sequence: A Gradebook (CS 1, Python)

One running example (a gradebook) for the whole sequence, so students learn only the new idea and not a new scenario each time. Each step is about 10-15 minutes. Have students predict the output before running anything.

**Mental model for the board:** a 2D list is a list where each item is itself a list. Rows are students, and columns are assignments.

---

## Step 1: Why we need it (the "aha")

Start with what they already know:

```python
alice = [90, 85, 100]
bob   = [70, 88, 92]
cara  = [100, 95, 98]
```

Ask: "What if there are 30 students?" Then bundle them:

```python
students = ['alice', 'bob', 'cara']
grades = [[90, 85, 100],
          [70, 88, 92],
          [100, 95, 98]]
```

## Step 2: Indexing (predict first)

```python
print(grades[0])       # ?
print(grades[1][2])    # ?
print(len(grades))     # ? (rows)
print(len(grades[0]))  # ? (columns)
```

The rule: `grades[row][col]`. Read it left to right as "first get the row, then get the item in it."

## Step 3: Nested loops to traverse

```python
for row in range(len(grades)):
    for col in range(len(grades[row])):
        print(grades[row][col], end=" ")
    print()
```

Then show the friendlier version and discuss when each is better:

```python
for student in grades:
    for score in student:
        print(score, end=" ")
    print()
```

## Step 4: Row and column calculations

**Row (one student's average):**

```python
for i in range(len(grades)):
    total = 0
    for score in grades[i]:
        total += score
    print("Student", i, "average:", total / len(grades[i]))
```

**Column (one assignment's average), which is the harder one:**

```python
for col in range(len(grades[0])):
    total = 0
    for row in range(len(grades)):
        total += grades[row][col]
    print("Assignment", col, "average:", total / len(grades))
```

Have students notice that the loops swap order: rows outside for row stats, columns outside for column stats.

## Step 5: Modifying

```python
grades[1][0] = 75               # fix one grade
grades.append([88, 91, 79])     # add a student
grades[0].append(95)            # add an assignment for one student
```

Ask what breaks if only one student gets a 4th grade. This leads naturally into "rectangular" vs. "ragged" lists.

**Pitfall demo (worth 5 minutes):**

```python
bad = [[0] * 3] * 3
bad[0][0] = 99
print(bad)   # all three rows changed!

good = [[0] * 3 for _ in range(3)]
```

Present it as "same list, three names." It sets up references later.

## Step 6: Add names (a second structure)

```python
names = ["Alice", "Bob", "Cara"]
# names[i] goes with grades[i]
```

Exercise: find the student with the highest average and print their name. This is the first real "combine two ideas" problem.

## Step 7: Capstone (choose one)

- **Gradebook report:** print a table with names, each score, and an average.
- **Drop the lowest:** for each student, compute the average without their lowest score.
- **Curve it:** build a new 2D list where every grade is +5, capped at 100.
- **Classes:** a 3D-lite extension where `schedule[student][class]` holds a letter grade, and students count the A's.

---

## Teaching tips

- **Draw the grid** and trace the loops with a finger or highlighter. Most 2D list errors are row/column mix-ups.
- **Use non-square data** (3 students × 4 assignments), so `len(grades)` and `len(grades[0])` can't be confused.
- **Name loop variables meaningfully:** `row`/`col` or `student`/`assignment`, not `i`/`j`.
- **Alternatives to the gradebook:** tic-tac-toe board, seating chart, image pixels, or a map. Tic-tac-toe works well for the capstone if you want students to write a "check for a winner" function.
