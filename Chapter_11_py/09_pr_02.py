class Animals:
    animalType = "Mammal"

class Pets(Animals):
    colour = "White"

class Dog(Pets):
    @staticmethod
    def bark():
        print("Bhau bhau!")

d = Dog()
d.bark()