DSA – Sorting Algorithms

1. What is Sorting?

Sorting is the process of arranging data in a particular order, usually ascending or descending.

Example:

Unsorted array:

[5, 2, 8, 1, 3]

Sorted array:

[1, 2, 3, 5, 8]

2. Types of Sorting

1. Ascending Order: Arranging elements from smallest to largest.
2. Descending Order: Arranging elements from largest to smallest.

3. Bubble Sort

Bubble Sort is a simple sorting algorithm that repeatedly compares two adjacent elements and swaps them if they are in the wrong order.

Python Code

arr = [5, 2, 8, 1, 3]
n = len(arr)
for i in range(n):
    for j in range(0, n-i-1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]
print(arr)

Output:

[1, 2, 3, 5, 8]

Time Complexity:

* Best Case: O(n) with an optimized early-stop version.
* Average Case: O(n²)
* Worst Case: O(n²)

4. Selection Sort

Selection Sort repeatedly finds the smallest element from the unsorted portion and places it at the correct position.

Python Code

arr = [5, 2, 8, 1, 3]
n = len(arr)
for i in range(n):
    min_index = i
    for j in range(i+1, n):
        if arr[j] < arr[min_index]:
            min_index = j
    arr[i], arr[min_index] = arr[min_index], arr[i]
print(arr)

Output:

[1, 2, 3, 5, 8]

Time Complexity:

* Best Case: O(n²)
* Average Case: O(n²)
* Worst Case: O(n²)

5. Insertion Sort

Insertion Sort builds a sorted portion of the array one element at a time by inserting each element into its correct position.

Python Code

arr = [5, 2, 8, 1, 3]
for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        arr[j+1] = arr[j]
        j -= 1
    arr[j+1] = key
print(arr)

Output:

[1, 2, 3, 5, 8]

Time Complexity:

* Best Case: O(n)
* Average Case: O(n²)
* Worst Case: O(n²)

6. Comparison of Sorting Algorithms

Algorithm	Best Case	Average Case	Worst Case
Bubble Sort (optimized)	O(n)	O(n²)	O(n²)
Selection Sort	O(n²)	O(n²)	O(n²)
Insertion Sort	O(n)	O(n²)	O(n²)

7. Advantages of Sorting

* Makes searching easier.
* Organizes data systematically.
* Helps in data analysis.
* Makes information easier to understand.

Conclusion

Sorting algorithms are important in Data Structures and Algorithms. Bubble Sort, Selection Sort, and Insertion Sort are basic algorithms that help us understand how data can be arranged efficiently.
