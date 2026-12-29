# Python Dictionaries and Sets

# Creating a dictionary
student = {
    "name": "Sakshi",
    "age": 19,
    "branch": "Cyber Security",
    "marks": 95.5
}

print("Student:", student)

# Accessing dictionary elements
print("Name:", student["name"])
print("Age:", student["age"])

# Adding and updating dictionary elements
student["city"] = "Hoshiarpur"
student["age"] = 20
print("Updated Student:", student)

# Dictionary methods
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())
print("Branch:", student.get("branch"))

# Removing a dictionary element
removed_marks = student.pop("marks")
print("Removed Marks:", removed_marks)
print("Remaining Student:", student)

# Creating a set
numbers = {1, 2, 2, 3, 4, 4, 5}
print("Numbers:", numbers)

# Set operations
numbers.add(6)
numbers.discard(1)
print("Updated Numbers:", numbers)

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print("Union:", A | B)
print("Intersection:", A & B)
print("Difference:", A - B)
print("Symmetric Difference:", A ^ B)
