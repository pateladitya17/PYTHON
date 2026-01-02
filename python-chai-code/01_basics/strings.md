>>> name = "aditya"
>>> ch = name[2]
>>> print(ch)
i
>>> print(name[0:4])
adit
>>> lst = "012345678"
>>> lst[:]
'012345678'
>>> lst[:8]
'01234567'
>>> lst[0:]
'012345678'
>>> lst[0:8:2]
'0246'
>>> lst[0:8:3]
'036'


name = "patel Aditya"
>>> print(name.upper())
PATEL ADITYA

print(name.lower())
patel aditya

str = "  patel  "
>>> print(str.strip())
patel

print(name.replace("Aditya", "aaadi"))
patel aaadi

## convert string to list
name = "aditya, harshil, dhyan, akash"
print(name.split(", "))
['aditya', 'harshil', 'dhyan', 'akash']

## give starting index
name = "patel aditya"
>>> print(name.find("aditya"))
6
>>>
## not found
>>> print(name.find("Aditya"))
-1
>>> print(name.count("a"))
3
>>>

## paceholder- add variable
>>> chai_type = "Masala"  
>>> quantity = 2
>>> order = "I ordered {} cups of {} chai"
>>> order
'I ordered {} cups of {} chai'
>>> print(order.format(quantity, chai_type))
I ordered 2 cups of Masala chai
>>>

## list to string
>>> names = ["addi", "chaudhary", "aako", "dhanji"]
>>> names
['addi', 'chaudhary', 'aako', 'dhanji']
>>> print("-".join(names))
addi-chaudhary-aako-dhanji
>>>

>>> str = "patel sir"
>>> print(len(str))
9
>>>

### we use \ so we easily use "" in outer "" 
chai = "he said, \"MAsala chai is awesome\""
>>> chai
'he said, "MAsala chai is awesome"'
>>>

>>> chai = "Masala\nChai"
>>> chai
'Masala\nChai'
>>> print(chai)
Masala
Chai

### raw strig
chai = r"Masala\nChai"
>>> print(chai)
Masala\nChai

>>> chai = r"c:\user\pwd"
>>> print(chai)
c:\user\pwd

### if we not use raw string
chai = "c:\user\pwd"
  File "<stdin>", line 1
    chai = "c:\user\pwd"
           ^^^^^^^^^^^^^
SyntaxError: (unicode error) 'unicodeescape' codec can't decode bytes in position 2-3: truncated \uXXXX escape

### \ is unicodees so unicodeescape we use \\ 
>>> chai = "c:\\user\\pwd"
>>> print(chai)
c:\user\pwd
>>>

>>> name
'patel aditya'
>>> print("patel" in name)
True
>>> print("patelll" in name)
False
>>>