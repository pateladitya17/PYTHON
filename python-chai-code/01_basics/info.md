here __pycache__ folder is the byte code folder
program convert into byte code and than python virtual machine run the program
byte code created when every file run but mostly hidden but when we import any function then it is visible

in pycache folder we have .pyc file it is compiled python (frozen binaries)

source change & python version
 hello_chai.cpython-312.pyc
 works only for imported files
 not for top level file (only one file in folders)

 # python virtual machine PVM
 code loop to iterate byte code
 run time engine
 also known as python interpreter

# byte code
is not machine code
python specific interpretation
cpython(standard implementation)- by default
others - jpython, iron python, stackless, pypy


# cells
write python to open cell

import os
os.getcwd()
'C:\\Users\\Admin\\Desktop\\python-chai-code\\01_basics'

for c in "chai":
...     print(c)
...
c
h
a
i

import sys
sys.platform
'win32'

import math
>>> math.pi
3.141592653589793

import random
>>> random.random()
0.6764449788334883
>>> random.choice([1,2,3,4,5])
2

>>> name = "patel"
>>> name[2]
't'
>>> name[-1]
'l'
>>> name[0] = "a"
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'str' object does not support item assignment

>>> dir(name)
['__add__', '__class__', '__contains__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getnewargs__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__mod__', '__mul__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__rmod__', '__rmul__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', 'capitalize', 'casefold', 'center', 'count', 'encode', 'endswith', 'expandtabs', 'find', 'format', 'format_map', 'index', 'isalnum', 'isalpha', 'isascii', 'isdecimal', 'isdigit', 'isidentifier', 'islower', 'isnumeric', 'isprintable', 'isspace', 'istitle', 'isupper', 'join', 'ljust', 'lower', 'lstrip', 'maketrans', 'partition', 'removeprefix', 'removesuffix', 'replace', 'rfind', 'rindex', 'rjust', 'rpartition', 'rsplit', 'rstrip', 'split', 'splitlines', 'startswith', 'strip', 'swapcase', 'title', 'translate', 'upper', 'zfill'] 
>>>

import hello_chai
chai or python
lemon tea
>>> hello_chai.chai("mint tea")
mint tea

hello_chai.per_one         
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: module 'hello_chai' has no attribute 'per_one'  

from importlib import reload
reload(hello_chai)
chai or python
lemon tea

hello_chai.per_one
'aditya'


# mutable & immutable
integer and string are immutable
means their given reference are not changeable

when x = 10, so x is pointed 10 reference in memory
but when we change x = 15, so x is poited new reference 15
we not change reference 10 in memory