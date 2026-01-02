# Function
# Block of statements that perform a specific task.

def calc_sum(a, b):
    sum = a + b
    print(sum)
    return sum

calc_sum(3, 8)


#function defination
def mul(a, b):       # parameters
    return a * b

cal = mul(12, 9)     # function call, arguments
print(cal)

def print_hello():
    print("hello")

output = print_hello()
print(output)           # None bcoz not return anything in function


def average(a, b, c):
    avg = (a+b+c)/3
    print(avg)
    return avg

average(11, 24, 33)

# two type of functions 
# 1) built in function  -> print(), len(), type(), range()
#print is built in function
print("aditya", end=" ")
print("patel")             # both print in same line


# 2) user defined functions

# default parameters
# Assigning a default value to parameter,
# which is used when no argument is passed.

def calc_prod(a, b=2):  # default value pass in end
    print( a * b)
    return a * b

calc_prod(3)