
# Day 5 - Python Lists
A. What is a List?
A list in Python is a data structure used to store multiple values in a single variable.
- Lists are ordered.
- Lists are mutable (can be changed).
- Lists allow duplicate values.
- Lists can contain different data types.
- Lists are created using square brackets [].

E. Important List Methods
Method	Purpose
append()	Adds an element at the end
insert()	Adds an element at a specific position
remove()	Removes a particular value
pop()	Removes an element by index (last by default)
sort()	Sorts the list
reverse()	Reverses the list
clear()	Removes all elements
len()	Returns the number of elements

# Creating a list
fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Original List:", fruits)

# Accessing elements--Each element has an index number. Indexing starts from 0
print("First Element:", fruits[0])
print("Last Element:", fruits[-1])

# Adding elements
fruits.append("Grapes")
print("After Append:", fruits)

fruits.insert(1, "Pineapple")
print("After Insert:", fruits)

# Removing elements
fruits.remove("Banana")
print("After Remove:", fruits)

fruits.pop()
print("After Pop:", fruits)

# List slicing - is used to access a specific range of elements

numbers = [10, 20, 30, 40, 50]
print("Slicing:", numbers[1:4])

# Finding length
print("Length:", len(numbers))

# Finding maximum and minimum
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))

# Traversing a list
print("List Elements:")
for item in numbers:
    print(item)
