# range()
# Range functions returns a sequence of numbers,
# starting from 0 by default, and increments by 1(by default)
# and stops before a specified number.
# range(start?, stop, step?)


for el in range(10):     # 0 to 9 elements
    print(el)

for el in range(1, 6):   # 1 to 5
    print(el)

for el in range(1, 10, 2):  # start 1 to 10 and increment by 2 
    print(el)


#practice

# 1
for i in range(1, 101):
    print(i)

#2
for i in range(100, 0, -1):
    print(i)

# 3
n = 7
for i in range(1, 11):
    print(n*i)