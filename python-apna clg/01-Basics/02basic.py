A,B = 2,3
Txt = "@"
# String & NUmeric Values can operate together with *
print(2*Txt*3)  #@@@@@@ means 2*3 = 6 times @

# String & String can operate with +
C,D = "2",3
Txt = "@"
# here first () solve and "2" + "@" = 2@ and after that *3 means 3 times repeat
print((C+Txt)*D)  # 2@2@2@
# print((D+Txt)*D) # error  means we not concatinate number and string

a,b,c = 2,3,4
print(a+b*c)  # 14

d,e = 10,5.0
f = d+e
print(f)  # 15.0  float output

#division E/F ans in floating value
E,F = 1,2
print(E/F)  # 0.5

#integer division E//F ans give in int 0
#but if any value is float then give ans in int but displayed as float

G,H = 1.5,3
print(G//H)  # 0.0  

# integer division is same as floor(A/B)

""" Remainder is negative when denominator(je bhage) is negative
jyare denominator negative so our remainder is negative """

I,J = -5,2
print(I%J)  # 1

K,L = 5,2
print(K%L)  # 1

M,N = 5,-2
print(M%N)  #-1


# input
# input() statement is used to accept values (using keyboard) from user

name = input("name: ")
age = int(input("age: "))
price = float(input("price: "))

print("my name is", name, "and i am", age, "years old")

# logical operators(not, and, or)  not > and > or
# membership operators(in, not in)
# identity operators(is, is not)
# bitwise operators(&, |, ^(xor))

