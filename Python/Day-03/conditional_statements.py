# Python – Day 03
# Topic: Conditional Statements

# 1. Simple If Statement
age = 20

if age >= 18:
    print("You are eligible to vote")


# 2. If-Else Statement
number = 7

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 3. If-Elif-Else Statement
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Grade D")


# 4. Nested If Statement
age = 22
has_id = True

if age >= 18:
    if has_id:
        print("Entry Allowed")
    else:
        print("ID Required")
else:
    print("Entry Not Allowed")


# 5. Positive, Negative or Zero
number = -5

if number > 0:
    print("Positive Number")
elif number < 0:
    print("Negative Number")
else:
    print("Zero")


# 6. Largest of Two Numbers
a = 25
b = 40

if a > b:
    print("A is greater")
else:
    print("B is greater")


# 7. Check Voting Eligibility
age = 19

if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")


# Learning Outcomes:
# - Understood if, if-else and if-elif-else.
# - Learned nested conditions.
# - Practised decision-making programs.
# - Understood comparison and logical conditions.
