
# Day 6 - Python Dictionaries

# Creating a dictionary
student = {
    "name": "Sakshi",
    "age": 19,
    "course": "BTech Cyber Security",
    "college": "RBPU"
}

# Accessing values
print("Student Name:", student["name"])
print("Age:", student["age"])
print("Course:", student["course"])

# Adding a new key-value pair
student["roll_no"] = 2505023

# Updating a value
student["age"] = 20

# Removing an element
student.pop("college")

# Displaying the complete dictionary
print("Updated Student Details:", student)

# Dictionary methods
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())
