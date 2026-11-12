from pet import Pet

class Student:
    def __init__(self, name, gpa, pet_name, pet_age):
        self.name = name
        self.gpa = gpa
        self.pet = Pet(pet_name, pet_age)

    def update_gpa(self, new_gpa):
        self.gpa = new_gpa

    def increment_gpa(self):
        self.gpa += 1

    def describe(self):
        print(self.name + "'s gpa is " + str(self.gpa) + " and their pet name is " + self.pet.name)

s1 = Student("Farrell", 3.1, "Pepper", 7)
# s2 = Student("Joe", 3.8, "Rover", 1, "Lab")
# s3 = Student("Ada", 4.0, "33rd South", 2, "Boa")

s1.describe()
# s2.describe()
# s3.describe()

