# 1)
cities = ["mahesana", "patan", "modasa", "ahmdavad", "gandhinagar"]

def print_len(list):
    print(len(list))

print_len(cities)

# 2)
def print_list(list):
    for el in list:
        print(el, end=", ")

print_list(cities)
print()

# 3)

def print_fact(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    print(fact)

print_fact(5)

# 4)

def convert(usd):
    inr = usd*85.35
    print(usd, "USD = ", inr,"INR")
   

convert(10)

# 5)

def odd_even(num):
    if num%2 == 0:
        print(num, "is even")
    else:
        print(num, "is odd")

odd_even(21)
