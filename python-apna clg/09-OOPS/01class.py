# OOP
# To map with real world scenarios, we started using objects in code
# This is called object oriented programming.

# Class is a blueprint for creating objects.

#creating class
class Person:
    name = "aditya"

#creating object(instance)
s1 = Person()
print(s1.name)



# Constructor (__init__Function)
# All classes have a function called _init_(),
# which is always executed when the object is being initiated.

class Car:
    brand = "mercedes"   # class attr

    #default constructors
    def __init__(self):
        pass
   
    #parameterized constructors
    def __init__(self, color, speed):   # self point to created object car1
        self.color = color             # obj attr
        self.speed = speed
        print("car is fantastic..!")

    def start(self):
        print("sit in car and stat with car keys,", self.color)

    def about_speed(self):
        return self.speed

car1 = Car("blue", 97)
print(car1.color, car1.speed)

car2 = Car("black", 80)
print(car2.color, car1.speed)
car2.start()
print(car2.about_speed())

print(Car.brand)

# data which is store inside class or object is called attributes
# obj attr > class attr

# Methods
# Methods are functions that belong to objects.

# Static Methods
# Methods that don't use the self parameter (work at class level)

# Decorators allow us to wrap another function in order to
# extend the behaviour of the wrapped function,
# without parmanently modifying it

#practice

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi", self.name, "your avg score is:", sum/3)

    @staticmethod      #decorator
    def collage():
        print("gec modasa")


s1 = Student("tony stark", [99, 98, 97])
s1.get_avg()

s1.name = "ironman"
s1.get_avg()
s1.collage()