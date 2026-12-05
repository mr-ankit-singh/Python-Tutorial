# Python heapq Module

# heapq is a built-in Python module.
# It provides an implementation of the Min-Heap data structure
# using a normal Python list.
#
# Heap kya hota hai?
# Heap ek complete binary tree hota hai jisme:
# - Min-Heap: parent node hamesha chhote ya barabar hota hai apne children se
# - Root element hamesha sabse chhota element hota hai (Min-Heap me)
#
# Python me by default sirf Min-Heap milta hai.
# Max-Heap banane ke liye hume values ko negative karke store karna padta hai.


# Important Functions in heapq Module
'''
  1. heapify(list)        -> List ko heap me convert karta hai
  2. heappush(heap, item) -> Heap me naya element insert karta hai
  3. heappop(heap)        -> Sabse chhota element remove aur return karta hai
  4. heappushpop(heap, x) -> Push + pop ek sath (push pehle, phir pop)
  5. heapreplace(heap, x) -> Pop + push ek sath (pop pehle, phir push)
  6. nlargest(n, list)    -> N sabse bade elements
  7. nsmallest(n, list)   -> N sabse chhote elements
'''


# 1. heapify()
# Kisi bhi normal list ko Min-Heap me convert karta hai (in-place).
# Useful in:
# - Priority Queue banane ke liye
# - Scheduling problems
# - Graph algorithms (Dijkstra, Prim's)

import heapq
numbers = [5, 1, 8, 3, 9, 2]
heapq.heapify(numbers)
print(numbers)   # Output: [1, 3, 2, 5, 9, 8]

# Note: Output list "sorted" nahi hoti,
# sirf heap-property follow karti hai (root sabse chhota hota hai)


# 2. heappush()
# Heap me ek naya element add karta hai, aur heap-property maintain karta hai.

import heapq
numbers = [1, 3, 2, 5, 9, 8]
heapq.heappush(numbers, 0)
print(numbers)   # Output: [0, 1, 2, 5, 9, 8, 3]

print(numbers[0])  # Output: 0 (hamesha sabse chhota element root pe hota hai)


# 3. heappop()
# Heap se sabse chhota element remove karke return karta hai.

import heapq
numbers = [1, 3, 2, 5, 9, 8]
smallest = heapq.heappop(numbers)
print(smallest)   # Output: 1
print(numbers)     # Output: [2, 3, 8, 5, 9]


# Example: Bar bar smallest nikalna (sorted order)

import heapq
numbers = [5, 1, 8, 3, 9, 2]
heapq.heapify(numbers)

while numbers:
    print(heapq.heappop(numbers), end=" ")

# Output: 1 2 3 5 8 9


# 4. heappushpop()
# Pehle push karta hai, phir pop karta hai.
# Ek hi operation me dono kaam - push pehle hota hai isliye
# agar naya element sabse chhota hai to wahi turant pop ho jayega.

import heapq
numbers = [2, 3, 5, 8, 9]
result = heapq.heappushpop(numbers, 1)
print(result)   # Output: 1
print(numbers)  # Output: [2, 3, 5, 8, 9]


# 5. heapreplace()
# Pehle pop karta hai, phir push karta hai.
# Ye heappushpop se ulta hai (pop pehle hota hai).

import heapq
numbers = [2, 3, 5, 8, 9]
result = heapq.heapreplace(numbers, 1)
print(result)   # Output: 2 (heap ka pehla/smallest element pop hua)
print(numbers)  # Output: [1, 3, 5, 8, 9]


# 6. nlargest() and nsmallest()
# List me se top N largest ya smallest elements nikalne ke liye.
# Useful in:
# - Top-K problems
# - Leaderboard
# - Top scorers, top salaries

import heapq
numbers = [5, 1, 8, 3, 9, 2, 7]

print(heapq.nlargest(3, numbers))   # Output: [9, 8, 7]
print(heapq.nsmallest(3, numbers))  # Output: [1, 2, 3]


# nlargest/nsmallest with key
students = [
    {"name": "Ankit", "marks": 85},
    {"name": "Rahul", "marks": 92},
    {"name": "Aman", "marks": 78},
]

top_2 = heapq.nlargest(2, students, key=lambda s: s["marks"])
print(top_2)
# Output:
# [{'name': 'Rahul', 'marks': 92}, {'name': 'Ankit', 'marks': 85}]


# ============================================================
# Max-Heap in Python (using negative trick)
# ============================================================

# Python me directly Max-Heap available nahi hai.
# Trick: Har value ko negative karke push karo,
# aur pop karte waqt wapas negative karke original value nikalo.

import heapq
numbers = [5, 1, 8, 3, 9, 2]

max_heap = []
for num in numbers:
    heapq.heappush(max_heap, -num)

print(-max_heap[0])   # Output: 9 (sabse bada element)

# Popping in descending order
while max_heap:
    print(-heapq.heappop(max_heap), end=" ")

# Output: 9 8 5 3 2 1


# ============================================================
# Real DSA Example 1: Kth Largest Element
# ============================================================

import heapq

def kth_largest(numbers, k):
    return heapq.nlargest(k, numbers)[-1]

numbers = [3, 2, 1, 5, 6, 4]
print(kth_largest(numbers, 2))   # Output: 5


# ============================================================
# Real DSA Example 2: Priority Queue / Task Scheduler
# ============================================================

# Tuple format: (priority, task_name)
# Heap tuple ke pehle element (priority) ke basis pe sort karta hai.

import heapq

tasks = []
heapq.heappush(tasks, (3, "Write report"))
heapq.heappush(tasks, (1, "Fix urgent bug"))
heapq.heappush(tasks, (2, "Reply to email"))

while tasks:
    priority, task = heapq.heappop(tasks)
    print(priority, "->", task)

# Output:
# 1 -> Fix urgent bug
# 2 -> Reply to email
# 3 -> Write report


# ============================================================
# Real DSA Example 3: Merge K Sorted Lists
# ============================================================

import heapq

list1 = [1, 4, 7]
list2 = [2, 5, 8]
list3 = [3, 6, 9]

merged = list(heapq.merge(list1, list2, list3))
print(merged)   # Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]


# ============================================================
# Quick Comparison
# ============================================================

# heapify(list)        -> List ko heap banata hai
# heappush(heap, x)     -> Element add karta hai
# heappop(heap)         -> Smallest element nikal ke deta hai
# heappushpop(heap, x)  -> Push pehle, phir pop
# heapreplace(heap, x)  -> Pop pehle, phir push
# nlargest(n, list)     -> Top N bade elements
# nsmallest(n, list)    -> Top N chhote elements
# merge(*iterables)     -> Multiple sorted iterables ko merge karta hai


# ============================================================
# Most Important heapq Use-Cases for DSA
# ============================================================

#                    heapq
#                      |
#        +-------------+--------------+
#        |             |              |
#   Priority Queue  Kth Largest/   Dijkstra's /
#   (Scheduling)    Smallest       Prim's Algorithm
#                   Problems


# ============================================================
# Quick Revision
# ============================================================

# heapq
#     -> Min-Heap implementation using a list
#
# heapify()
#     -> Convert list into heap
#
# heappush() / heappop()
#     -> Insert / remove smallest element
#
# nlargest() / nsmallest()
#     -> Top N elements without fully sorting
#
# Max-Heap trick
#     -> Store negative values


# ============================================================
# Easy Memory Trick
# ============================================================

# heapify     -> "MAKE HEAP"
# heappush    -> "ADD"
# heappop     -> "REMOVE SMALLEST"
# nlargest    -> "TOP N BIG"
# nsmallest   -> "TOP N SMALL"
