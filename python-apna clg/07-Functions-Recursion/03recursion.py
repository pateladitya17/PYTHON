# Recursion
# When a function calls itself repeatedly.

# print n to 1 backwards

#recursive function
def show(n):
    if(n == 0):   # base case(stoping condition in loops)
        return    # control return
    print(n)
    show(n-1)
    print("END")

show(5)

# return n!
def fact(n):
    if(n == 0 or n == 1):
        return 1
    return n * fact(n-1)
    
output = fact(5)
print(output)


# practice

# 1)
def cal_sum(n):
    if(n == 0):
        return 0
    return cal_sum(n-1) + n

    
sum = cal_sum(5)
print(sum)

# 2)
def print_list(list, idx=0):
    if(idx == len(list)):
        return
    print(list[idx])
    print_list(list, idx+1)
    
fruits = ["mango", "litchi", "apple", "banana", "grapes"]

print_list(fruits)
