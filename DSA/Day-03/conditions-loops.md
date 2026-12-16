# DSA – Day 03
## Topic: Conditional Statements and Loops

### 1. Conditional Statements
Conditional statements are used to make decisions in a program based on specific conditions.

Types:
- if statement
- if-else statement
- if-elif-else statement
- Nested if statement

### 2. If Statement
The if statement executes a block of code only when the given condition is true.

Example:
```python
age = 20

if age >= 18:
    print("Eligible to vote")
```

### 3. If-Else Statement
The if-else statement executes one block if the condition is true and another block if it is false.

Example:
```python
number = 10

if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

### 4. If-Elif-Else Statement
It is used when multiple conditions need to be checked.

Example:
```python
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
else:
    print("Grade C")
```

### 5. Loops
Loops are used to execute a block of code repeatedly until a specific condition is met or a sequence ends.

Types:
- For loop
- While loop

### 6. For Loop
A for loop is used to iterate over a sequence or a range of values.

Example:
```python
for i in range(1, 6):
    print(i)
```

Output:
```text
1
2
3
4
5
```

### 7. While Loop
A while loop executes repeatedly as long as its condition remains true.

Example:
```python
i = 1

while i <= 5:
    print(i)
    i += 1
```

### 8. Difference Between For and While Loop

| For Loop                                  |             While Loop |
|-------------------------------------------|-------------------------------------|
| Used to iterate over a sequence or range. | Used while a condition is true. |
| Often used when iterations are known.     | Often used when iterations are unknown. |
| Updates the loop variable through iteration.| Usually requires manual updating. |

### 9. Dry Run
A dry run means manually tracing a program step by step to understand its execution.

Example:
```python
for i in range(1, 4):
    print(i * 2)
```

Output:
```text
2
4
6
```

### 10. Important Problem-Solving Concepts
- Identify the input.
- Understand the required output.
- Write the logic.
- Create an algorithm.
- Draw a flowchart if needed.
- Test the solution using sample inputs.

### Conclusion
Conditional statements help programs make decisions, while loops help repeat instructions. Both are important foundations of problem-solving and Data Structures and Algorithms.
