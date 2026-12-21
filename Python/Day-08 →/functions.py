# Day 08 – Python Functions

## 1. What is a Function?

A function is a block of reusable code that performs a specific task. Functions help reduce code repetition and make programs easier to understand.

### Syntax
```python
def function_name():
    statements
```

### Example
```python
def greet():
    print("Hello Sakshi!")

greet()
```

**Output:**
```text
Hello Sakshi!
```

## 2. Parameters and Arguments

- **Parameters:** Variables defined inside the function definition.
- **Arguments:** Actual values passed to a function when calling it.

```python
def add(a, b):
    print(a + b)

add(10, 20)
```

**Output:** `30`

Here, `a` and `b` are parameters, while `10` and `20` are arguments.

## 3. Return Statement

The `return` statement sends a value back from a function to the caller.

```python
def add(a, b):
    result = a + b
    return result

answer = add(10, 20)
print(answer)
```

**Output:** `30`

### Difference Between print() and return

- `print()` displays information on the screen.
- `return` sends a value back to the calling code.
- Returned values can be stored and reused.

## 4. Default Parameters

Default parameters have predefined values that are used when an argument is not provided.

```python
def greet(name="Student"):
    print("Hello", name)

greet()
greet("Sakshi")
```

**Output:**
```text
Hello Student
Hello Sakshi
```

## 5. Multiple Parameters

A function can accept multiple parameters.

```python
def calculate_sum(a, b, c):
    return a + b + c

result = calculate_sum(10, 20, 30)
print(result)
```

**Output:** `60`

## 6. Types of Function Arguments

1. Positional Arguments – Values are passed according to parameter position.
2. Keyword Arguments – Values are passed using parameter names.
3. Default Arguments – Parameters have predefined values.
4. Variable-Length Arguments – Functions accept multiple arguments.

### Keyword Arguments
```python
def student(name, age):
    print(name, age)

student(age=19, name="Sakshi")
```

### Variable-Length Arguments
```python
def add_numbers(*numbers):
    print(sum(numbers))

add_numbers(10, 20, 30, 40)
```

**Output:** `100`

## 7. Practical Programs

### Program 1: Addition Using Function
```python
def calculate_sum(a, b):
    return a + b

print(calculate_sum(10, 20))
```

### Program 2: Check Even or Odd
```python
def check_even(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_even(15))
```

### Program 3: Calculate Average
```python
def calculate_average(a, b, c):
    average = (a + b + c) / 3
    return average

print(calculate_average(80, 90, 100))
```

### Program 4: Find Grade
```python
def find_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "D"

print(find_grade(85))
```

## 8. Important Points

- Functions are defined using the `def` keyword.
- Functions improve code reusability.
- Parameters are defined in the function definition.
- Arguments are supplied during a function call.
- The `return` statement sends a value back.
- A function without an explicit return statement returns `None`.
- A function executes when it is called.



---

**Day 08 Completed – Python Functions** 🐍
