>>> tea = ["black", "green", "white", "oolang"]
>>> tea
['black', 'green', 'white', 'oolang']
>>> print(tea[1:])
['green', 'white', 'oolang']
>>> print(tea[1:3])
['green', 'white']
>>> print(tea[:])  
['black', 'green', 'white', 'oolang']
>>> print(tea[-2])
white
>>>
>>> tea[3] = "herbal"
>>> print(tea)
['black', 'green', 'white', 'herbal']
>>>

### treat lemon as a array and add as a one one character
 tea[1:2]
['green']
>>> tea[1:2] = "lemon"
>>> tea
['black', 'l', 'e', 'm', 'o', 'n', 'white', 'herbal']
>>>

### solution
>>> tea[1:2] = ["lemon"]
>>> tea
['black', 'lemon', 'e', 'm', 'o', 'n', 'white', 'herbal']
>>>
tea[1:3]
['lemon', 'e']
>>> tea[1:3] = ["green", "Masala"]
>>> tea
['black', 'green', 'Masala', 'm', 'o', 'n', 'white', 'herbal']
>>>

['black', 'green', 'Masala', 'm', 'o', 'n', 'white', 'herbal']
###
>>> tea[1:1]
[]


tea[1:1] = ["test", "test"]
>>> tea
['black', 'test', 'test', 'test', 'test', 'green', 'Masala', 'm', 'o', 'n', 'white', 'herbal']

>>> tea[1:3]
['test', 'test']

>>> tea[1:5] = []
>>> tea
['black', 'green', 'Masala', 'm', 'o', 'n', 'white', 'herbal']
>>>

### loops
for t in tea:
...     print(t, end="-")
... 
black-green-Masala-m-o-n-white-herbal->>> 
>>> for t in tea:        
...     print(t, end=",")  
... 
black,green,Masala,m,o,n,white,herbal,>>> 

### add item at last in list
>>> tea.append("Oolong")
>>> tea
['black', 'green', 'Masala', 'm', 'o', 'n', 'white', 'herbal', 'Oolong']

### conditions
>>> if "Oolong" in tea:
...     print("i have oolong tea")
... 
i have oolong tea
>>>

### delete last item and return it
>>> tea.pop()
'Oolong'
>>> tea
['black', 'green', 'Masala', 'm', 'o', 'n', 'white', 'herbal']
>>>

### remove particular item
>>> tea.remove("m")
>>> tea
['black', 'green', 'Masala', 'o', 'n', 'white', 'herbal']
>>>

## insert item
tea.insert(1, "oolong")
>>> tea
['black', 'oolong', 'green', 'Masala', 'o', 'n', 'white', 'herbal']
>>>

### copy the list, here both references are different
>>> tea_copy = tea.copy()
>>> tea_copy
['black', 'oolong', 'green', 'Masala', 'o', 'n', 'white', 'herbal']
>>>

### loop comprehensive / list comprehension
>>> squared_num = [x**2 for x in range(10)]
>>> squared_num                            
[0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
>>>
>>> even_num = [x*2 for x in range(10)]  
>>> even_num
[0, 2, 4, 6, 8, 10, 12, 14, 16, 18]
>>>