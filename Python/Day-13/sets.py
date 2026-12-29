#python
# ==================================================
# DAY 13 - SETS PRACTICAL
# ==================================================


# PART 1: SET METHODS AND OPERATIONS

# 1. Creating a Set
numbers = {10, 20, 30, 40}
print("Original Set:", numbers)


# 2. Duplicate Values Are Automatically Removed
values = {10, 20, 20, 30, 30}
print("Set without Duplicates:", values)


# 3. add() - Add One Element
numbers.add(50)
print("After add:", numbers)


# 4. update() - Add Multiple Elements
numbers.update([60, 70, 80])
print("After update:", numbers)


# 5. remove() - Remove an Element
numbers.remove(20)
print("After remove:", numbers)


# 6. discard() - Remove an Element Safely
numbers.discard(100)
print("After discard:", numbers)


# 7. pop() - Remove an Arbitrary Element
removed = numbers.pop()
print("Removed Element:", removed)
print("After pop:", numbers)


# 8. copy() - Create a Copy
numbers_copy = numbers.copy()
print("Copied Set:", numbers_copy)


# 9. len() - Count Elements
print("Total Elements:", len(numbers))


# 10. in - Check Membership
print(30 in numbers)


# 11. not in - Check Non-membership
print(100 not in numbers)


# 12. union() - Combine Two Sets
A = {1, 2, 3}
B = {3, 4, 5}

print("Union:", A.union(B))


# 13. intersection() - Find Common Elements
print("Intersection:", A.intersection(B))


# 14. difference() - Find Elements in First Set Only
print("Difference:", A.difference(B))


# 15. symmetric_difference() - Find Non-common Elements
print("Symmetric Difference:", A.symmetric_difference(B))


# 16. intersection_update() - Keep Common Elements
set_a = {1, 2, 3}
set_b = {2, 3, 4}

set_a.intersection_update(set_b)
print("After intersection_update:", set_a)


# 17. difference_update() - Remove Common Elements
set_c = {1, 2, 3}
set_d = {2, 3, 4}

set_c.difference_update(set_d)
print("After difference_update:", set_c)


# 18. symmetric_difference_update()
set_e = {1, 2, 3}
set_f = {3, 4, 5}

set_e.symmetric_difference_update(set_f)
print("After symmetric_difference_update:", set_e)


# 19. issubset() - Check Subset
small = {1, 2}
large = {1, 2, 3, 4}

print("Is Subset:", small.issubset(large))


# 20. issuperset() - Check Superset
print("Is Superset:", large.issuperset(small))


# 21. isdisjoint() - Check No Common Elements
X = {1, 2}
Y = {3, 4}

print("Are Disjoint:", X.isdisjoint(Y))


# 22. Set Operators
A = {1, 2, 3}
B = {3, 4, 5}

print("Union Operator | :", A | B)
print("Intersection Operator & :", A & B)
print("Difference Operator - :", A - B)
print("Symmetric Difference Operator ^ :", A ^ B)


# 23. clear() - Remove All Elements
numbers_copy.clear()
print("After clear:", numbers_copy)


# 24. Loop Through a Set
print("\nSet Loop:")

for number in numbers:
    print(number)


# ==================================================
# PART 2: PRACTICAL QUESTION 1
# SUSPICIOUS URL MONITORING
# ==================================================

"""
Question:

A security monitoring system receives suspicious URLs
from email reports and SMS reports.

Create two sets and perform the following operations:
1. Add new URLs.
2. Remove an unwanted URL.
3. Combine both URL sets.
4. Find common URLs.
5. Find URLs exclusive to email reports.
6. Find URLs that are not common.
7. Check subset and superset relationships.
8. Check whether two sets are disjoint.
9. Update the URL database.
"""

print("\n========== SUSPICIOUS URL MONITORING ==========")

email_urls = {
    "fake-bank.com",
    "login-alert.com",
    "secure-payment.com"
}

sms_urls = {
    "fake-bank.com",
    "free-prize.com",
    "unknown-wallet.com"
}

# Add a URL
email_urls.add("fake-login.com")

# Add multiple URLs
sms_urls.update(["fake-reward.com", "fake-login.com"])

# Remove unwanted URL
sms_urls.discard("unknown-wallet.com")

# Combine both sets
all_urls = email_urls.union(sms_urls)
print("All URLs:", all_urls)

# Find common URLs
common_urls = email_urls.intersection(sms_urls)
print("Common URLs:", common_urls)

# Find email-only URLs
email_only = email_urls.difference(sms_urls)
print("Email Only:", email_only)

# Find unique URLs
unique_urls = email_urls.symmetric_difference(sms_urls)
print("Unique URLs:", unique_urls)

# Check subset and superset
print("Email is subset:", email_urls.issubset(all_urls))
print("All URLs are superset:", all_urls.issuperset(email_urls))

# Check disjoint
print("Are Disjoint:", email_urls.isdisjoint(sms_urls))

# Update URL database
email_urls.update(["fake-account.com", "fake-security.com"])
print("Updated Email URLs:", email_urls)


# ==================================================
# PART 3: PRACTICAL QUESTION 2
# COLLEGE EVENT REGISTRATION
# ==================================================

"""
Question:

A college organises a technical event.
Students register for Python and Cyber Security workshops.

Create two sets of registered student IDs.

Perform the following operations:
1. Add new registrations.
2. Remove a cancelled registration.
3. Find students registered for both workshops.
4. Find students registered only for Python.
5. Find students registered only for Cyber Security.
6. Find all registered students.
7. Find students registered for only one workshop.
8. Check subset, superset and disjoint relationships.
9. Update registration records.
10. Create a backup and clear temporary records.
"""

print("\n========== COLLEGE EVENT REGISTRATION ==========")

python_students = {101, 102, 103, 104, 105}
cyber_students = {103, 104, 105, 106, 107}

# Add registrations
python_students.add(108)
cyber_students.update([109, 110])

# Remove cancelled registration
python_students.discard(102)

# Find common students
common_students = python_students.intersection(cyber_students)
print("Students in Both Workshops:", common_students)

# Python-only students
python_only = python_students.difference(cyber_students)
print("Python Only:", python_only)

# Cyber Security-only students
cyber_only = cyber_students.difference(python_students)
print("Cyber Security Only:", cyber_only)

# All registered students
all_students = python_students.union(cyber_students)
print("All Registered Students:", all_students)

# Students in only one workshop
unique_students = python_students.symmetric_difference(cyber_students)
print("Students in Only One Workshop:", unique_students)

# Check subset and superset
print("Common Students Subset:", common_students.issubset(all_students))
print("All Students Superset:", all_students.issuperset(python_students))

# Check disjoint
print("Are Workshop Lists Disjoint:", python_students.isdisjoint(cyber_students))

# Demonstrate intersection_update()
common_test = python_students.copy()
common_test.intersection_update(cyber_students)
print("Common After intersection_update:", common_test)

# Demonstrate difference_update()
python_test = python_students.copy()
python_test.difference_update(cyber_students)
print("Python Only After difference_update:", python_test)

# Demonstrate symmetric_difference_update()
unique_test = python_students.copy()
unique_test.symmetric_difference_update(cyber_students)
print("Unique After symmetric_difference_update:", unique_test)

# Create backup
student_backup = all_students.copy()
print("Registration Backup:", student_backup)

# Remove an arbitrary registration from backup
removed_student = student_backup.pop()
print("Removed Student:", removed_student)

# Clear temporary backup
student_backup.clear()
print("Cleared Backup:", student_backup)

# Count total registrations
print("Total Registered Students:", len(all_students))


# ==================================================
# END OF SETS PRACTICAL
# ==================================================
