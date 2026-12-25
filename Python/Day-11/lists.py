# Python Lists - Day 11

# Creating a list
students = ["Sakshi", "Rahul", "Priya", "Aman", "Simran"]

print("Student List:", students)

# Accessing elements
print("First Student:", students[0])
print("Last Student:", students[-1])

# Adding an element
students.append("Karan")
print("After Adding:", students)

# Removing an element
students.remove("Rahul")
print("After Removing:", students)

# Sorting numbers
numbers = [45, 12, 78, 23, 56, 10, 90, 34, 67, 5]

numbers.sort()
print("Sorted Numbers:", numbers)

# Finding sum
print("Sum:", sum(numbers))

# Looping through a list
print("All Students:")

for student in students:
    print(student)
