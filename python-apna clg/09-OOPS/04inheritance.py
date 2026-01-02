# Inheritance
# When one class(child/derived) derives the properties &
# methods of another class(parent/base). 

# types of inheritance
# Single Inheritance  -> single parent -> single child

# Multi-level Inheritance
# parent -> child -> child


class Car:
    @staticmethod
    def start():
        print("car started..")

    @staticmethod
    def stop():
        print("car stopped.")

class ToyotaCar(Car):
    def __init__(self, brand):
        self.brand = brand

# car1 = ToyotaCar("fortuner")
# car2 = ToyotaCar("prius")

# print(car1.name)
# print(car1.start())

class Fortuner(ToyotaCar):
    def __init__(self, type):
        self.type = type 

car1 = Fortuner("diesel")
car1.start()


# multiple Inheritance
# multiple parent -> single child

class A:
    varA = "welcome to class A"

class B:
    varB = "welcome to class B"

class C(A, B):
    varC = "welcome to class C"

c1 = C()

print(c1.varC)
print(c1.varB)
print(c1.varA)
