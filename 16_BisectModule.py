# Python bisect Module

# bisect is a built-in Python module.
# It provides functions to work with SORTED lists efficiently
# using Binary Search internally.
#
# Isse hum sorted list me:
# - Kisi element ko dhundh sakte hain (kaha insert hoga)
# - Kisi element ko sahi position pe insert kar sakte hain
# Ye sab O(log n) time me hota hai (binary search ki wajah se),
# lekin insertion khud O(n) hota hai (list shift hone ki wajah se).


# Important Functions in bisect Module
'''
  1. bisect_left(list, x)   -> x insert karne ki leftmost position batata hai
  2. bisect_right(list, x)  -> x insert karne ki rightmost position batata hai
  3. bisect(list, x)        -> bisect_right jaisa hi hai (default)
  4. insort_left(list, x)   -> x ko leftmost sahi position pe insert karta hai
  5. insort_right(list, x)  -> x ko rightmost sahi position pe insert karta hai
  6. insort(list, x)        -> insort_right jaisa hi hai (default)
'''


# NOTE: bisect module hamesha maan ke chalta hai ki
# di gayi list PEHLE SE SORTED hai.
# Agar list sorted nahi hogi to result galat aa sakta hai.


# 1. bisect_left()
# List me x ko insert karne ki sabse left (pehli) valid position batata hai.
# Agar x already list me hai, to uske left side wali position return hoti hai.

import bisect
numbers = [1, 3, 4, 4, 6, 8]

position = bisect.bisect_left(numbers, 4)
print(position)   # Output: 2 (index 2 pe pehla 4 hai)


# 2. bisect_right() / bisect()
# List me x ko insert karne ki sabse right (aakhri) valid position batata hai.
# Agar x already list me hai, to uske right side wali position return hoti hai.

import bisect
numbers = [1, 3, 4, 4, 6, 8]

position = bisect.bisect_right(numbers, 4)
print(position)   # Output: 4 (dono 4 ke baad wali position)

position2 = bisect.bisect(numbers, 4)
print(position2)  # Output: 4 (bisect_right jaisa hi)


# Difference between bisect_left and bisect_right

import bisect
numbers = [1, 3, 4, 4, 6, 8]

print(bisect.bisect_left(numbers, 4))    # Output: 2
print(bisect.bisect_right(numbers, 4))   # Output: 4

# Matlab:
# bisect_left  -> duplicate values ke SABSE PEHLE index deta hai
# bisect_right -> duplicate values ke SABSE BAAD wala index deta hai


# 3. insort_left() and insort_right()
# Ye functions x ko sahi sorted position pe DIRECTLY insert kar dete hain.
# List ko manually sort karne ki zaroorat nahi padti.

import bisect
numbers = [1, 3, 4, 6, 8]

bisect.insort_left(numbers, 5)
print(numbers)   # Output: [1, 3, 4, 5, 6, 8]

bisect.insort_right(numbers, 5)
print(numbers)   # Output: [1, 3, 4, 5, 5, 6, 8]


# insort() -> insort_right jaisa hi kaam karta hai

import bisect
numbers = [1, 3, 4, 6, 8]
bisect.insort(numbers, 7)
print(numbers)   # Output: [1, 3, 4, 6, 7, 8]


# ============================================================
# Why use bisect instead of normal search?
# ============================================================

# Normal list me search karna: O(n) time  -> "in" operator, linear search
# bisect module se search karna: O(log n) time -> Binary Search
#
# Agar list bahut badi hai aur sorted hai,
# to bisect use karna bahut fast hota hai.


# ============================================================
# Real DSA Example 1: Find Insert Position
# ============================================================

# Problem: Ek sorted list me di gayi value ko
# kaha insert karna chahiye taki list sorted rahe.

import bisect
numbers = [1, 3, 5, 7, 9]

position = bisect.bisect_left(numbers, 6)
print(position)   # Output: 3 (6 ko index 3 pe insert karna chahiye)


# ============================================================
# Real DSA Example 2: Grade System
# ============================================================

# Problem: Marks ke basis pe grade nikalna.

import bisect

def grade(marks):
    breakpoints = [35, 50, 70, 90]
    grades = ["F", "D", "C", "B", "A"]
    index = bisect.bisect(breakpoints, marks)
    return grades[index]

print(grade(85))   # Output: B
print(grade(45))   # Output: D
print(grade(95))   # Output: A
print(grade(20))   # Output: F


# ============================================================
# Real DSA Example 3: Maintaining a Sorted List while Inserting
# ============================================================

# Problem: Elements ko ek-ek karke insert karte jao,
# lekin list hamesha sorted honi chahiye.

import bisect

numbers = []
values_to_insert = [5, 1, 8, 3, 9, 2]

for value in values_to_insert:
    bisect.insort(numbers, value)
    print(numbers)

# Output:
# [5]
# [1, 5]
# [1, 5, 8]
# [1, 3, 5, 8]
# [1, 3, 5, 8, 9]
# [1, 2, 3, 5, 8, 9]


# ============================================================
# Real DSA Example 4: Count Elements Less Than X
# ============================================================

import bisect
numbers = [1, 3, 4, 4, 6, 8]

count = bisect.bisect_left(numbers, 6)
print(count)   # Output: 4 (1, 3, 4, 4 -> ye 4 elements 6 se chhote hain)


# ============================================================
# Quick Comparison
# ============================================================

# bisect_left(list, x)   -> Leftmost insert position (binary search)
# bisect_right(list, x)  -> Rightmost insert position (binary search)
# bisect(list, x)        -> bisect_right jaisa hi
# insort_left(list, x)   -> Insert at leftmost sorted position
# insort_right(list, x)  -> Insert at rightmost sorted position
# insort(list, x)        -> insort_right jaisa hi


# ============================================================
# Most Important bisect Use-Cases for DSA
# ============================================================

#                    bisect
#                      |
#        +-------------+--------------+
#        |             |              |
#  Binary Search   Maintaining     Grade/Range
#  (find position)  Sorted Order   based Problems


# ============================================================
# Quick Revision
# ============================================================

# bisect_left / bisect_right
#     -> Sorted list me insert position dhundhna (Binary Search)
#
# insort_left / insort_right
#     -> Sorted list me direct insert karna
#
# Important:
#     -> List hamesha pehle se sorted honi chahiye


# ============================================================
# Easy Memory Trick
# ============================================================

# bisect_left   -> "FIND LEFT SPOT"
# bisect_right  -> "FIND RIGHT SPOT"
# insort_left   -> "INSERT AT LEFT SPOT"
# insort_right  -> "INSERT AT RIGHT SPOT"
