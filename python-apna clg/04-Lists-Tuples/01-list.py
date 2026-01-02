# List -> A built-in data type that stores set of values
#it can store elements of different type (int, float str, etc...)

marks = [94.4, 76.5, 97.2, 67.3, 71.7]
print(marks)
print(type(marks)) # list

print(marks[3])  # 67.3
print(len(marks))  # 5

# string are immutable in python
# lists are mmutable in python
marks[1] = 64.8
print(marks[1]) # 64.8 -> 


# slicing

student = ["aditya", 21, "mehsana", 384212] # [-4, -3, -2, -1]

print(student[1 : 3])   # [21, mehsana]
print(student[ : ])     # whole list
print(student[-2 : -1]) # [mehsana]


numbers = [5, 2, 8, 9, 11, 6, 1]

numbers.append(4)         # adds one element at the end
print(numbers)

numbers.sort()            # sorts in ascending order
print(numbers.sort())     # None -> not return anything  because change in original list
print(numbers)            # change in original list

numbers.sort(reverse=True)  # sorts in descending order
print(numbers)

counter = [1, 2, 3, 4, 5]
counter.reverse()          #reverses list
print(counter)

counter.insert(3, 8)   # insert(idx, ele)
print(counter)         # insert element at index

# character also sort like a, b, c, d
fruits = ["lichi", "apple", "banana", "banana"]
fruits.sort()
print(fruits)

fruits.remove("banana")  # removes first occurrence of element
print(fruits)

fruits.pop(2)   # pop(idx)  removes element at idx
print(fruits)
