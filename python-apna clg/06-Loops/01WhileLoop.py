# count = 5
# while count >= 1 :
#     print("hello", count)
#     count -= 1

# i = 1   # iterator & loop run is iteration
# while i <= 5:
#     print("jay mataji")
#     i+=1

# print("Loop ended")


#practice
# 1
i = 1
while i <= 100 :
    print(i)
    i+=1


j = 100
while j >= 1 :
    print(j)
    j-=1

# n number table
n = 7
k = 1
while k <= 10 :
    print(n*k)
    k+=1


square = []

a = 1
while a <= 10 :
    square.append(a*a)
    a+=1

print(square)

# traverse on square
idx = 0
while idx < len(square) :
    print(square[idx])
    idx+=1

# find element in tuple
nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

x = 36

b = 0
while b < len(nums) :
    if(nums[b] == x):
        print(x, "FOUND AT IDX", b)
        break
    b+=1


