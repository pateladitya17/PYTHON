movies = []
movies.append(input("enter 1st movie: "))
movies.append(input("enter 2st movie: "))
movies.append(input("enter 3st movie: "))

print(movies)


list1 = [1, 2, 1]
list2 = [1, 2, 3]

copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 == list1):
    print("palindrome")
else:
    print("not palindrome")


grades = ("C", "D", "A", "A", "B", "B", "A")

count = grades.count("A")
print(count)

marks = ["C", "D", "A", "A", "B", "B", "A"]

marks.sort()
print(marks)