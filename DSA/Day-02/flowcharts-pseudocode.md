
# DSA Day 02 - Flowcharts and Pseudocode

## 1. Flowchart

A flowchart is a graphical representation of an algorithm or process. It uses different symbols connected by arrows to show the sequence of steps.

## 2. Common Flowchart Symbols

| Symbol | Purpose |
|---|---|
| Oval | Start or End |
| Rectangle | Process or calculation |
| Diamond | Decision (Yes/No) |
| Parallelogram | Input or Output |
| Arrow | Direction of flow |

## 3. Pseudocode

Pseudocode is a simple, informal way of writing the steps of an algorithm using plain language and programming-like statements. It is not written in the exact syntax of any programming language.

### Example: Check Even or Odd

START

INPUT N

IF N MOD 2 = 0 THEN
    PRINT "Even"
ELSE
    PRINT "Odd"
END IF

STOP

## 4. Flowchart vs Pseudocode

| Flowchart | Pseudocode |
|---|---|
| Uses graphical symbols | Uses written statements |
| Shows steps visually | Explains steps in text |
| Uses arrows to show flow | Uses words like IF, ELSE and WHILE |
| Easy to understand visually | Easy to convert into code |

## 5. Example: Add Two Numbers

START

INPUT A, B

SUM = A + B

PRINT SUM

STOP

## 6. Example: Find the Largest of Two Numbers

START

INPUT A, B

IF A > B THEN
    PRINT A
ELSE
    PRINT B
END IF

STOP

## 7. Example: Sum of Numbers from 1 to N

START

INPUT N

SUM = 0
I = 1

WHILE I <= N
    SUM = SUM + I
    I = I + 1
END WHILE

PRINT SUM

STOP

## 8. Conclusion

Flowcharts and pseudocode help us plan the logic of a program before writing actual code. They make algorithms easier to understand, design, and debug.
