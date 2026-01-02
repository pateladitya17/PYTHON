# POlymorphism : OPerator Overloading
# When the same operator is allowed to have different
# meaning according to the context.

print(1 + 2) # 3
print(type(1))    # class  int
# means one class int is exists and in define that 
# + is add two number

print("aadi" + "patel") # concatenate
print(type("aadi"))     # class str
# means one class str is exists and in define that 
# + is concatenate two str

print([1, 2, 3] + [4, 5, 6]) # merge
print(type([1, 2, 3]))       # class  list


# Dunder functions ->  __function__
# this used to define operator in class to do specific work


class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(self.real, "i + ", self.img, "j")

# dunder function
    def __add__(self, num2):
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal, newImg)
    
    def __sub__(self, num2):
        newReal = self.real - num2.real
        newImg = self.img - num2.img
        return Complex(newReal, newImg)

num1 = Complex(1, 3)
num1.showNumber()

num2 = Complex(4, 6)
num2.showNumber()

# num3 = num1.add(num2)
# num3.showNumber()

num3 = num1 - num2
num3.showNumber()