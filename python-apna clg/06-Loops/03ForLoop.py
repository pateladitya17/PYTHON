# For Loop
# loops are used for sequential traversal.
#for traversing list, string, tuples etc...

veggies = ["pototo", "tomato", "brijal", "ladyfinger", "cucumber"]

for val in veggies :
    print(val)


tup = (1, 2, 4, 5, 7, 8, 3)

for num in tup :
    print(num)



# but if use simple print statement , it is executed after break execute
str = "aditya patel"

for char in str :
    if(char == "e"):
        print("e found")
        break
    print(char)

print("loop ends1")

# else we use in when we use break statement like
# else not run when break statement execute
# else case on whole loop run means when condition hit

for char in str :
    if(char == "e"):
        print("e found")
        break
    print(char)
else:
    print("loop ends2")


# linear search
nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 49)
x = 49

idx = 0
for el in nums :
    if(el == x) :
        print("number found at idx", idx)
        break
    idx += 1