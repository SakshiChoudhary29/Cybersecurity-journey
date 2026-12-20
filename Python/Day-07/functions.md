Python Functions

1. What is a Function?

A function is a reusable block of code that performs a specific task. Functions help us avoid writing the same code repeatedly.

2. Defining a Function

In Python, we use the def keyword to create a function.

def greet():
    print("Hello, Welcome to Python!")

3. Calling a Function

To execute a function, we call it using its name followed by parentheses.

def greet():
    print("Hello Sakshi!")
greet()

Output:

Hello Sakshi!

4. Parameters and Arguments

* Parameters are variables written inside the function definition.
* Arguments are actual values passed when calling the function.

def add(a, b):
    print(a + b)
add(10, 20)

Output:

30

5. Return Statement

The return statement sends a value back from a function. The returned value can be stored in a variable or used in another calculation.

def add(a, b):
    return a + b
result = add(10, 20)
print(result)

Output:

30

6. Difference Between print() and return

print()	return
Displays output on screen.	Sends a value back to the caller.
Does not automatically provide a usable result to the caller.	Returned value can be stored and reused.
Used for displaying information.	Used for passing results.

7. Default Parameters

A default parameter has a value already assigned in the function definition.

def greet(name="Student"):
    print("Hello", name)
greet()
greet("Sakshi")

Output:

Hello Student
Hello Sakshi

8. Multiple Parameters

A function can accept multiple parameters.

def calculate(a, b, c):
    return a + b + c
print(calculate(10, 20, 30))

Output:

60

9. Practical Examples

Example 1: Calculate Average

def average(a, b):
    return (a + b) / 2
print(average(10, 20))

Example 2: Check Even or Odd

def check_number(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"
print(check_number(7))

Example 3: Find Largest of Three Numbers

def largest(a, b, c):
    return max(a, b, c)
print(largest(10, 25, 15))

Conclusion

Functions make Python programs reusable, organized, readable, and easier to maintain. They are an important concept in programming.
