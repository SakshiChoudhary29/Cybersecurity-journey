# Day 6 – Searching Algorithms

## 1. Introduction

Searching is the process of finding a particular element in a collection of data.

Searching algorithms help us locate elements efficiently.

There are two basic searching algorithms:

- Linear Search
- Binary Search

## 2. Linear Search

Linear Search checks each element one by one until the required element is found.

### Working
1. Start from the first element.
2. Compare it with the target element.
3. If it matches, return its position.
4. Otherwise, move to the next element.
5. Continue until the element is found or the list ends.

### Example

Array: [10, 20, 30, 40, 50]

Target: 30

- Compare 10 with 30 → Not found.
- Compare 20 with 30 → Not found.
- Compare 30 with 30 → Found!

### Time Complexity
- Best Case: O(1)
- Average Case: O(n)
- Worst Case: O(n)

Linear Search works on both sorted and unsorted data.

## 3. Binary Search

Binary Search is an efficient searching algorithm that repeatedly divides a sorted collection into two halves.

### Working
1. Find the middle element.
2. Compare it with the target.
3. If equal, the element is found.
4. If the target is smaller, search the left half.
5. If larger, search the right half.
6. Repeat until found or no elements remain.

### Example

Array: [10, 20, 30, 40, 50]

Target: 40

- Middle element = 30.
- 40 is greater than 30, so search the right half.
- Compare 40 with 40.
- Element found!

### Time Complexity
- Best Case: O(1)
- Average Case: O(log n)
- Worst Case: O(log n)

**Important:** Binary Search requires sorted data.

## 4. Difference Between Linear and Binary Search

| Linear Search                      |            Binary Search |
|------------------------------------|------------------------------------------|
| Checks elements one by one.        | Divides the search space into halves. |
| Works on sorted and unsorted data. | Requires sorted data. |
| Time complexity O(n).              | Time complexity O(log n). |
| Simple to implement.               | Comparatively more complex. |

## 5. Applications

- Searching names in a list.
- Finding records in databases.
- Searching products in online stores.
- Finding elements in sorted arrays.

## Conclusion

Searching algorithms are important concepts in DSA. Linear Search is simple, while Binary Search is faster for large sorted datasets.
