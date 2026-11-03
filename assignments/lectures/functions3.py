import student

def format_report(name, scores):
    """Build one line of text summarizing a student."""
    avg = student.score_average(scores)
    return name + ": average " + str(avg) + " -> " + student.letter_grade(avg)

def main():
    students = []

    new_student = student.Student()
    new_student.name = "Ada"
    new_student.scores = [95, 88, 92, 89]
    students.append(new_student)

    new_student = student.Student()
    new_student.name = "Grace"
    new_student.scores = [72, 85, 78, 81]
    students.append(new_student)

    new_student = student.Student()
    new_student.name = "Linus"
    new_student.scores = [55, 62, 48, 0]
    students.append(new_student)

    new_student = student.Student()
    new_student.name = "Mork"
    new_student.scores = [25, 53, 68, 81]
    students.append(new_student)

    for s in students:
        print(format_report(s.name, s.scores))

    print(students[0].scores)
    student.add_grade(students[0], 99)
    print(students[0].scores)

main()