# Python – Recursion

## 1. Introduction to Recursion

Recursion is a programming technique in which a function calls itself to solve a problem.

A recursive function solves a problem by breaking it into smaller versions of the same problem until it reaches a condition where it can stop.

**Example:**

```python
def hello():
    print("Hello")
    hello()
```

This function calls itself repeatedly. However, it has no stopping condition, so it will eventually cause a `RecursionError`.

## 2. Important Components of Recursion

Every properly designed recursive function has two important components:

### A. Base Case

- The condition that stops the recursion.
- It prevents the function from calling itself forever.
- Without a base case, recursion may continue until Python raises a `RecursionError`.

### B. Recursive Case

- The part where a function calls itself.
- Each call should move closer to the base case.

**Example:**

```python
def count(n):
    if n == 0:       # Base case
        return

    print(n)
    count(n - 1)     # Recursive case

count(5)
```

**Output:**

```text
5
4
3
2
1
```

## 3. Syntax of Recursion

```python
def function_name(parameters):

    if base_condition:
        return result

    return function_name(smaller_problem)
```

## 4. How Recursion Works

Consider this program:

```python
def show(n):
    if n == 0:
        return

    print(n)
    show(n - 1)

show(3)
```

**Execution:**

1. show(3) prints 3 and calls show(2).
2. show(2) prints 2 and calls show(1).
3. show(1) prints 1 and calls show(0).
4. show(0) reaches the base case and stops.

**Output:**

```text
3
2
1
```

## 5. Understanding the Call Stack

Python uses a call stack to manage function calls.

Each recursive call is stored on the stack until it finishes executing.

For example:

```python
def fun(n):
    if n == 0:
        return

    print(n)
    fun(n - 1)

fun(3)
```

The calls happen in this order:

```text
fun(3)
   |
fun(2)
   |
fun(1)
   |
fun(0) → Base case
```

After reaching the base case, the function calls return in reverse order.

## 6. Examples of Recursion

### Example 1: Print numbers from N to 1

```python
def print_num(n):
    if n == 0:
        return

    print(n)
    print_num(n - 1)

print_num(5)
```

Output:

```text
5
4
3
2
1
```

### Example 2: Sum of first N natural numbers

```python
def cal_sum(n):
    if n == 0:
        return 0

    return cal_sum(n - 1) + n

print(cal_sum(5))
```

Output:

```text
15
```

Explanation:

```text
cal_sum(5) = cal_sum(4) + 5
           = cal_sum(3) + 4 + 5
           = cal_sum(2) + 3 + 4 + 5
           = cal_sum(1) + 2 + 3 + 4 + 5
           = cal_sum(0) + 1 + 2 + 3 + 4 + 5
           = 0 + 1 + 2 + 3 + 4 + 5
           = 15
```

### Example 3: Factorial using recursion

Factorial is the product of all positive integers from 1 to a given number.

Formula:

n! = n × (n-1)!

Base case:

0! = 1

```python
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))
```

Output:

```text
120
```

### Example 4: Print numbers from 1 to N

```python
def print_num(n):
    if n == 0:
        return

    print_num(n - 1)
    print(n)

print_num(5)
```

Output:

```text
1
2
3
4
5
```

Notice that the recursive call comes before print(n), so printing happens while the function calls return.

### Example 5: Calculate power of a number

```python
def power(a, b):
    if b == 0:
        return 1

    return a * power(a, b - 1)

print(power(2, 3))
```

Output:

```text
8
```

## 7. Recursion vs Iteration

Iteration means repeating a block of code using loops such as for and while.

| Recursion | Iteration |
|---|---|
| Function calls itself | Uses loops |
| Requires a base case | Requires a loop condition |
| Uses the call stack | Usually uses less extra memory |
| Can make code shorter for recursive problems | Often more memory-efficient |
| May cause RecursionError | Does not have recursion-depth issues |

## 8. Advantages of Recursion

1. Makes some complex problems easier to solve.
2. Can produce shorter and cleaner code.
3. Useful for tree and graph problems.
4. Useful in divide-and-conquer algorithms.
5. Helps solve problems that naturally contain smaller subproblems.

## 9. Disadvantages of Recursion

1. Uses additional memory for function calls.
2. Can be slower than iteration because of function-call overhead.
3. Incorrect base cases can cause infinite recursion.
4. Deep recursion can cause RecursionError in Python.
5. Sometimes difficult for beginners to understand and debug.

## 10. Applications of Recursion

Recursion is commonly used in:

- Factorial calculation.
- Fibonacci series.
- Tree traversal.
- Graph traversal.
- Binary search (recursive implementation).
- Tower of Hanoi.
- Divide-and-conquer algorithms.
- Backtracking problems.

## 11. Important Points to Remember

- Recursion means a function calling itself.
- Every recursive function needs a base case.
- The recursive case should move towards the base case.
- Python manages recursive calls using a call stack.
- Recursive calls return in reverse order.
- Too many recursive calls can cause RecursionError.
- Recursion and iteration can solve many of the same problems.

## 12. Practice Questions

### Beginner Level

1. Write a recursive function to print numbers from 1 to 10.
2. Write a program to print numbers from 10 to 1.
3. Find the sum of the first N natural numbers using recursion.
4. Find the factorial of a number using recursion.
5. Calculate the power of a number using recursion.

### Intermediate Level

6. Write a recursive function to calculate the nth Fibonacci number.
7. Find the sum of digits of a number using recursion.
8. Reverse a string using recursion.
9. Count the number of digits in a number using recursion.
10. Find the greatest common divisor (GCD) using recursion.

---

**Conclusion:**

Recursion is an important programming concept in which a function calls itself to solve smaller problems. Understanding base cases, recursive cases, and the call stack is essential for writing correct recursive programs. It is also an important foundation for learning advanced DSA concepts.
