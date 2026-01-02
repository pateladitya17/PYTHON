>>> int (2.23)
2
>>> float(33)
33.0
>>> 'chai' + 'code'
'chaicode'           overloading
>>> 


>>> 'chai' * 3
'chaichaichai'
>>>
>>> 
>>> x,y,z = 2,3,4
>>> x, y, z
(2, 3, 4)
>>> x +1, y *2
(3, 6)
>>> y % 2
1
>>> z**3
64
>>> 2 ** 1000
10715086071862673209484250490600018105614048117055336074437503883703510511249361224931983788156958581275946729175531468251871452856923140435984577574698574803934567774824230985421074605062371141877954182153046474983581941267398767559165543946077062914571196477686542167660429831652624386837205668069376
>>> 
>>> result = 1/3.0
>>> result
0.3333333333333333
>>>     
>>> repr('chai')
"'chai'"
- Shows the exact value of the object
- Adds quotes and escape characters
- Used when you want to see how    Python stores the value
- Python talking to Python

>>> str('chai')
'chai'
- Converts the object into a readable string
- No extra quotes inside
- Python talking to humans

>>> print('chai')
chai
- Uses str() internally
- Shows clean text on the screen


>>> 1 < 2
True
>>> 5.0 == 5.0
True
>>> 4.0 != 5.0
True
>>> x,y,z
(2, 3, 4)
>>> x < y < z    same as a - (x < y) and (y < z)
True
>>> 
>>> 1 == 2 < 3   same as (1 == 2) and (2 < 3)
False
>>> 

>>> import math
>>> math.floor(3.7)
3
>>> math.floor(-3.7)
-4
>>> math.ceil(3.3)
4
>>> math.ceil(-3.3)
-3
>>> math.trunc(3.8)    towards the zero
3
>>> math.trunc(-3.8)
-3
>>> 

>>> 2 + 1j
(2+1j)
>>> (2 + 1J) * 3
(6+3j)
>>> 

>>> 0o20    octal number
16
>>> 0o21
17
>>> 0x12    hexadecimal number
18
>>> 0xa1
161
>>> 0xff
255
>>> 0b10    binary number
2
>>> 
>>> oct(63)
'0o77'
>>> hex(15)
'0xf'
>>> hex(22)
'0x16'
>>> bin(8)
'0b1000'
>>> 

>>> int(64)
64
>>> int('64', 8)
52
>>> int('64', 16)
100
>>> int('10000', 2)
16

bitwise operations
>>> x = 1       
>>> x << 2     left shift by 2
4


import random
>>> random.random()
0.1322017990638774
>>> random.randint(1, 10)
2
>>> random.randint(1, 10)
8
>>>

>>> l1 = [1,2,3,4,5,6,7]
>>> random.choice(l1)
6
>>> random.choice(l1)
2
>>> random.shuffle(l1)
>>> l1
[4, 1, 3, 5, 2, 7, 6]
>>> 

>>> 0.1 + 0.1 + 0.4
0.6000000000000001
>>> 0.1 + 0.1 + 0.1
0.30000000000000004
>>> 0.1 + 0.1 + 0.1 - 0.3
5.551115123125783e-17
>>> (0.1 + 0.1 + 0.1) - 0.3
5.551115123125783e-17
>>> 

>>> from decimal import Decimal
>>> Decimal('0.1') + Decimal('0.1') + Decimal('0.1')
Decimal('0.3')
>>> 
Decimal('0.1') + Decimal('0.1') + Decimal('0.1') - Decimal('0.3')
Decimal('0.0')
>>> 
from fractions import Fraction
>>> myFra = Fraction(2, 7)
>>> myFra
Fraction(2, 7)
>>> 

## set
>>> setone = {1, 2, 3, 4}
>>> setone & {1, 4}
{1, 4}
>>> setone | {1, 3, 8}
{1, 2, 3, 4, 8}
>>> setone - {1, 2, 3, 4}
set()

type({})
<class 'dict'>

bcoz here empty{} denoted as a dictionary
so we denoted empty set as - set()

## boolean
>>> type(True)
<class 'bool'>
>>> True == 1
True
>>> False == 0
True
>>> True is 1
<stdin>:1: SyntaxWarning: "is" with 'int' literal. Did you mean "=="?
False

True + 4    true treat as a -> 1 
5