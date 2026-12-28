# Python Tuples

# Creating a tuple
student = ("Sakshi", 19, "BTech Cyber Security", 8.5)

# Printing tuple
print("Student Details:", student)

# Accessing elements
print("Name:", student[0])
print("Age:", student[1])
print("Course:", student[2])

# Finding length
print("Total Elements:", len(student))

# Tuple methods
numbers = (10, 20, 10, 30, 10, 40)

print("Count of 10:", numbers.count(10))
print("Index of 30:", numbers.index(30))

# Tuple concatenation
a = (1, 2, 3)
b = (4, 5, 6)

print("Combined Tuple:", a + b)

# Day 12 - Python Tuples Practical

# 1. Creating a Tuple
numbers = (10, 20, 30, 40, 50)
print("Numbers:", numbers)

# 2. Checking Data Type
print("Data Type:", type(numbers))

# 3. Accessing Elements
print("First Element:", numbers[0])
print("Last Element:", numbers[-1])

# 4. Tuple Length
print("Length of Tuple:", len(numbers))

# 5. Counting Elements
values = (10, 20, 10, 30, 10, 40)
print("Count of 10:", values.count(10))

# 6. Finding Index
print("Index of 30:", values.index(30))

# 7. Tuple Slicing
print("Sliced Tuple:", numbers[1:4])

# 8. Tuple Concatenation
a = (1, 2, 3)
b = (4, 5, 6)
print("Concatenated Tuple:", a + b)

# 9. Tuple Repetition
print("Repeated Tuple:", a * 2)

# 10. Single Element Tuple
single = (100,)
print("Single Element Tuple:", single)
print("Type:", type(single))

# 11. Looping Through a Tuple
fruits = ("Apple", "Banana", "Mango")

print("Fruits:")
for fruit in fruits:
    print(fruit)

# 12. Student Details
student = ("Sakshi", 19, "BTech Cyber Security", 8.5)

print("\nStudent Details:")
print("Name:", student[0])
print("Age:", student[1])
print("Course:", student[2])
print("CGPA:", student[3])
