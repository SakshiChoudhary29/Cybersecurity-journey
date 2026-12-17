
# Day 04 - Loops in Python

# 1. For Loop
print("For Loop:")
for i in range(1, 6):
    print(i)

# 2. While Loop
print("\nWhile Loop:")
i = 1
while i <= 5:
    print(i)
    i += 1

# 3. Break Statement
print("\nBreak Statement:")
for i in range(1, 6):
    if i == 3:
        break
    print(i)

# 4. Continue Statement
print("\nContinue Statement:")
for i in range(1, 6):
    if i == 3:
        continue
    print(i)



# 5. range function:returns a sequence of numbers, starting from 0 by default,
#  and increments by 1 (by default), and stops before a specified number.

for i in range(5):#stops before 5
   print(i)

for i in range(2, 5):#starts from 2 and stops before 5
    print(i)

for i in range(2, 10, 3):#starts from 2 and stops before 10 and increments by 3
  print(i)  


# 6. pass statement: used as a placeholder for future code. when the pass statement is executed, 
     # nothing happens, but you avoid getting an error when empty code is not allowed.

for i in range(5):
   pass 
print("This is a pass statement example")


# 7. Multiplication Table
num = 5
print("\nMultiplication Table:")
for i in range(1, 11):
    print(num, "x", i, "=", num * i)
