# class Sample:
#     a = "Ajeet"

# obj = Sample()
# obj.a = "Ankita"

# print(Sample.a)
# print(obj.a)

# # Ans --> No, it does not change the class attribute...



# problem no. 4
class Calculator:
    def __init__(self, num):
        self.number = num

    def square(self):
        print(f"The square of {self.number} is {self.number**2}")

    def squareRoot(self):
        print(f"The squareRoot of {self.number} is {self.number**0.5}")

    def cube(self):
        print(f"The cube of {self.number} is {self.number**3}")

    @staticmethod
    def greet():
        print("*******Hello, there welcome to the best calculator of the world!*******")

a = Calculator(9)
a.greet()
a.square()
a.squareRoot()
a.cube()
