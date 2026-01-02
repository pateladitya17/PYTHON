# del keyword
# used to delete object properties or object itself.

class Student:
    def __init__(self, name):
        self.name = name 

s1 = Student("aadi")
print(s1.name)
del s1.name
del s1
# print(s1.name)


# Private(like) attributes & methods
# Private attributes & methods are meant to be used only
# within the class and are not accessible from outside the class.

class Account:
    def __init__(self, acc_no, acc_pass):
        self.acc_no = acc_no
        self.__acc_pass = acc_pass     # __write to private

    def __hello(self):
        print("hellLLOOo")

    def welcome(self):
        self.__hello()

    def reset_pass(self):
        print(self.__acc_pass)

acc1 = Account("12345", "abcde")

print(acc1.acc_no)
# print(acc1.__acc_pass)    give error
# print(acc1.__hello())     give error
print(acc1.welcome())
print(acc1.reset_pass())

