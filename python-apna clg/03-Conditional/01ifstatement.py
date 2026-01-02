# light = input("light: ")

# if(light == "red"):
#     print("stop")
# elif(light == "yellow"):
#     print("look")
# elif(light == "green"):
#     print("go")
# else:
#     print("light is broken")


# marks = int(input("marks: "))

# if(marks >= 90):
#     print("A")
# elif(marks >=80 and marks < 90):
#     print("B")
# elif(marks >= 70 and marks < 80):
#     print("C")
# else:
#     print("D")


# A = int(input("A : "))
# G = input("M/F : ")

# if((A == 1 or A == 2) and G == "M"):
#     print("fee is 100")
# elif(A == 3 or A == 4 or G == "F"):
#     print("fee is 200") 
# elif( A == 5 and G == "M"):
#     print("fee is 300")
# else:
#     print("no fee")


#nesting
age = 92

if(age >= 18):
    if(age >= 80):
        print("cannot drive")
    else:
        print("can drive")
else:
    print("cannot drive")



num1 = int(input("num1: "))
num2 = int(input("num2: "))
num3 = int(input("num3: "))

if(num1 > num2 and num1 > num3):
    print("greatest number is: ", num1)
elif(num2 > num3):
    print("greatest number is: ", num2)
else:
    print("greatest number is: ", num3)