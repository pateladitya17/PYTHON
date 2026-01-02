# Object Types / Data Types

- Number : 1234, 3.1415, 3+4j, 0b111, Decimal(), Fraction()
- String : 'spam', "Bob's", b'a\x01c', u'sp\xc4m'
- List : [1, [2, "three"], 4.5], list(range(10))
- Tuple : (1, 'spam', 4, 'U'), tuple('spam'), namedtuple
- Dictionary : {'food': 'spam', 'taste: 'yum'}, dict(hours=10)

- Set : set('abc'), {'a', 'b', 'c'}

- File : open('eggs.txt'), open(r'C:\ham.bin', 'wb')

- Boolean : True, False
- None : None
- Functions, modules, classes

- Advance : Decorators, Generators, Iterators, MetaProgramming





## list
lst = [123, "chai", 3.14]
>>> lst
[123, 'chai', 3.14]
>>> len(lst)
3
>>> lst[1]
'chai'
>>> lst[-2]
'chai'
>>> 

## dictionary
myD = {'one':'lwmon', 'two':'ginger', 'comic
':'naagraj'}
>>> myD
{'one': 'lwmon', 'two': 'ginger', 'comic': 'naagraj'}
>>> myD[comic]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'comic' is not defined
>>> myD['comic']
'naagraj'

## tuple
>>> tup = (1, 2, 3)
>>> tup
(1, 2, 3)
>>> tup[0]
1
>>> len(tup)
3

## memory
import sys
>>> sys.getrefcount(24601)
3
>>> sys.getrefcount("hitesh")
4294967295
>>> sys.getrefcount("h")     
4294967295
>>> sys.getrefcount("1")
4294967295

we not  find the actual reference count from memory


python ke andar koi deta type nahi hai 
variable ko koi deta type nahi milta
but memory ke andar jo reference hai uska data type hota hai or wo memory me hi assign hota hai


>>> l1 = [1,2,3]
>>> l2 = l1
>>> l1
[1, 2, 3]
>>> l2
[1, 2, 3]
>>> l1[0] = 44
>>> l1
[44, 2, 3]
>>> l2
[44, 2, 3]
>>> 


>>> 
>>> p1 = [1,2,3]
>>> p2 = p1
>>> p2 = [1,2,3]
>>> p1[0] = 55
>>> p1
[55, 2, 3]
>>> p2
[1, 2, 3]

>>> h1 = [1,2,3]
>>> h2 = h1[:]     create copy
>>> h1
[1, 2, 3]
>>> h2
[1, 2, 3]
>>> h1[0] = 55
>>> h1
[55, 2, 3]
>>> h2
[1, 2, 3]
>>> 

>>> import copy
>>> h3 = copy.copy(h1)
>>> h3
[55, 2, 3]
>>> h4 = copy.deepcopy(h1)
>>> h4
[55, 2, 3]
>>> 
>>> h1 == h4
True
>>> h1 is h4
False
>>> 