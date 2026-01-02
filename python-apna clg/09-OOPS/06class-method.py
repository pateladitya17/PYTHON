# class method
# A class method is bound to the class & receives the class
# as an implicit first argument
# note - static method can't access or modify class state
#      & generally for utility

class Person:
    name = "anonymos"

    # def changeName(self, name):
        # Person.name = name
        # self.__class__.name=name

    @classmethod
    def changeName(cls, name):
        cls.name = name

p1 = Person()
p1.changeName("rahul kumar")
print(p1.name)      # rahul kumar
print(Person.name)  # anonymos

# bcoz self.name create new variable in changeNAme method


# Property
# We use @property decorator on my any method in the class
# to use the method as a property.

class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
    
    # def calPercentage(self):
    #     self.percentage = str((self.phy + self.chem + self.math) / 3) + "%"
    
    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math) / 3) + "%"


stu1 = Student(98, 78, 90)
print(stu1.percentage)

stu1.phy = 70
print(stu1.percentage)
