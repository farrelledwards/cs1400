class Student:
    pass

def score_average(scores):
    """Return the average of a list of numbers."""
    return sum(scores) / len(scores)

def letter_grade(avg):
    """Convert a numeric average to a letter grade."""
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    return "F"

def add_grade(student, grade):
    print(student.name)
    student.scores.append(grade)