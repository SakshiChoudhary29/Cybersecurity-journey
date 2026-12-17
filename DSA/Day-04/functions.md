# Day 04 – Functions in DSA

## 1. What is a Function?
A function is a block of code designed to perform a specific task. It helps divide a large program into smaller and manageable parts.

## 2. Why Do We Use Functions?
- Code reusability.
- Reduces code repetition.
- Makes programs easier to understand.
- Improves code organization.
- Makes debugging easier.

## 3. Types of Functions
1. Built-in Functions – Functions already provided by a programming language.
2. User-defined Functions – Functions created by programmers according to their requirements.

## 4. Function Components
- Function Declaration: Specifies the function's name and parameters.
- Function Definition: Contains the actual code of the function.
- Function Call: Executes the function.
- Parameters: Variables mentioned in the function definition.
- Arguments: Actual values passed during a function call.
- Return Statement: Sends a result back to the calling function.

## 5. Syntax of a Function (C++)

```cpp
return_type function_name(parameters) {
    // statements
    return value;
}
```

## 6. Example Program

```cpp
#include <iostream>
using namespace std;

int add(int a, int b) {
    return a + b;
}

int main() {
    int result = add(10, 20);
    cout << "Sum = " << result;
    return 0;
}
```

Output:
```text
Sum = 30
```

## 7. Types Based on Arguments and Return Values

1. No arguments and no return value.
2. Arguments but no return value.
3. No arguments but returns a value.
4. Arguments and returns a value.

## 8. Important Terms

| Term | Meaning |
|---|---|
| Function | Block of reusable code |
| Parameter | Variable in function definition |
| Argument | Value passed to a function |
| Return | Sends a value back |
| Function Call | Executes a function |

## 9. Advantages of Functions
- Code reusability.
- Better readability.
- Easy maintenance.
- Less code duplication.
- Simplifies complex problems.

## 10. Conclusion
Functions are an important concept in programming and DSA. They help break complex problems into smaller tasks and make programs reusable, organized and easier to maintain.

---
**Learning Track:** DSA  
**Day:** 04  
**Topic:** Functions and Modular Programming
