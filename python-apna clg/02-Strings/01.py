str1 = "this is string.\nwe are writing code"
print(str1)

# for tab space
str2 = "i am aditya. \ti am 21 years old"
print(str2)

str3 = "jay"
str4 = "  mataji"

print(str3 + " " + str4)

# length of string
len1 = len(str4)
print(len1)  # 8

print(str4[3])  # a

#slicing

str5 = "aditya patel"

print(str5[ 1 : 4 ])  # dit -> ending idex not included
print(str5[ : 4 ])  # adi
print(str5[ 1 : ])  # ditya patel

print(str5[-3 : -1])  # te -> pachhd thi count thay -3 = 9 & -1 = 11

#String Function

str = "i am a coder"

print(str.endswith("er"))  # reutrns true if string end with substr

print(str.capitalize())  # capitalize first character

# if we want to chage in orignal str then -> str = str.capitalize

print(str.replace("coder", "programmer"))

print(str.find("am"))  # 2 -> return 1st index of 1st occurrer
print(str.find("adi")) # -1      

print(str.count("a"))  # 2 -> return count of word

name = input("enter name: ")
print(len(name))
print(name.count("$"))