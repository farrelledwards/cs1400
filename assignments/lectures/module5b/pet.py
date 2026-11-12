class Pet:
    def __init__(self, name, age, breed = "unknown"):
        self.name = name
        self.age = age
        self.breed = breed

    def describe(self):
        print(self.name, self.age, self.breed)