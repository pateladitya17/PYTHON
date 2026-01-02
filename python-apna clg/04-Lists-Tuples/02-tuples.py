# tupples
# a built-in data type that lets us create immutable sequences of values

tup = (87, 45, 69, 78, 12, 78)
# tup[0] = 43  we not change value
print(type(tup))   # tuple
print(tup[3])      # 78

tup1 = ()   # we create empty tuple

tup2 = (1,) # we always create one element tuple with ,

#otherwise
tup3 = (1)  # like one type of variable int

print(tup[1 : 3])

print(tup.index(78))   # 3 -> return index of first occurrence
print(tup.count(78))   # 2 -> counts total occurrences