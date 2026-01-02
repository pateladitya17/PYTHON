# Dictionary  as object
# dictionaries are used to store data values in key:value pairs
# they are unorderd, mutable(changeable) & don't allow duplicate keys

dict = {
    "name" : "aditya",
    "cgpa" : 9.6,
    "marks" : [98, 97, 95],
    "isadult" : True,
    12.88 : 93.4
}

print(type(dict))    #dict

print(dict["name"])  # aditya
dict["cgpa"] = 10    # change cgpa's value
dict["surname"] = "patel"  # add new key value

print(dict)

null_dict = {}  # empty dictionary

student = {
    "name" : "aadi",
    "subject" : {
        "phy" : 95,
        "chem" : 89,
        "math" : 91
    }
}

print(student)
print(student["subject"])
print(student["subject"]["chem"])

print(student.keys())           # dict_keys(['name', 'subject'])
print(list(student["subject"].keys()))  # convert in simple list

print(len(student))
print(student.values())        # returns all values
print(list(student.values()))

print(student.items())         # returns all (key, value) pairs as tuples
pair = (list(student.items()))
print(pair[0])                 # ('name', 'aadi')


print(student["name"])   # if we pass wrong key so give error
print(student.get("name"))  # but in this wrong key give None value

student.update({"city" : "mehsana"})

print(student)


words = {
    "cat" : "a small animal",
    "table" : ["a piece of furniture", "list of facts figures"]
}

marks = {}

x = int(input("enter phy : "))
marks.update({"phy" : x})

x = int(input("enter math : "))
marks.update({"math" : x})

x = int(input("enter chen : "))
marks.update({"chem" : x})

print(marks)