#Recursion:defined as the process of a function calling itself. It is used to solve problems that can be broken down into smaller, similar subproblems.
#Recursion is a powerful technique that allows us to solve complex problems by breaking them down into
def show(n):
    if n==0:#base case: the condition under which the recursion stops. It prevents infinite recursion and allows the function to return a value.
        return
    print(n)
    show(n-1)
show(4)

#call stack: a data structure that stores information about the active subroutines of a computer program. 
# It is used to keep track of function calls and their return addresses, allowing the program to return to the correct location after a function call is completed.

#factorial
def factorial(n):
    if n==0 or n==1:#base case
        return 1
    return n*factorial(n-1)#recursive case
print(factorial(5))


#practice question

def cal_sum(n):
    if n==0:#base case
        return 0
    
    return cal_sum(n-1)+n

print(cal_sum(5))
