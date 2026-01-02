# Set
# set is the collection of the unordered items
# each element in the set must be unique & immutable
# not store list and dictionary in  set

collection = {1, 2, 3, 4, 5, 5, "hello"}  # set once time show repeated value

print(collection)
print(type(collection))   # set
print(len(collection))   # set only unique value count

empty_set = set()        # empty set. syntax
print(type(empty_set))

# sets are mutable we add and remove elements
# elements in sets are immutable not change in element

numbers = set()

numbers.add(1)
numbers.add(2)
numbers.add(2)
numbers.add((1, "aadi"))

numbers.remove(2)
print(numbers)

# if we try to add list in give error unhashable type : list
# unhashable means changeable value bcoz converted hash value change when value change

numbers.clear()      # remove all element
print(len(numbers))

# numbers.pop()       # remove random one value and return value


set1 = {1, 2, 3, 4, 5, 6}
set2 = {1, 6, 7, 8, 9, 2, 3}

# union combines both set values & return new
set3 = set1.union(set2)
print(set3)

#intersection combines common values & return new
set4 = set1.intersection(set2)
print(set4)

#practice
values1 = { 9, "9.0" }  # thats way we store 9 and 9.0
 
value2 = {("int", 9), ("float", 9.0)}

print(value2)