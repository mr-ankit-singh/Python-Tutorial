# Python itertools Module

# itertools is a built-in Python module.
# It provides fast, memory-efficient tools for working with iterators.
# Ye functions loops ko chhota aur efficient banane me help karte hain,
# kyunki inke results LAZY hote hain (ek-ek karke generate hote hain,
# pura memory me store nahi hote).
#
# Useful in:
# - Combinatorics (permutations, combinations)
# - Infinite sequences
# - Grouping data
# - DSA problems


# Important Functions in itertools Module
'''
  1. count()         -> Infinite counting (start se aage badhta jata hai)
  2. cycle()         -> Ek sequence ko baar-baar repeat karta hai (infinite)
  3. repeat()        -> Ek value ko N baar (ya infinite) repeat karta hai
  4. permutations()  -> Sabhi possible arrangements (order matter karta hai)
  5. combinations()  -> Sabhi possible selections (order matter nahi karta)
  6. combinations_with_replacement() -> Combinations with repeat allowed
  7. product()       -> Cartesian product (jaise nested loops)
  8. chain()         -> Multiple iterables ko ek sath jodta hai
  9. groupby()       -> Consecutive same elements ko group karta hai
  10. accumulate()   -> Running total (cumulative sum) banata hai
'''


# 1. count()
# Ek number se start hoke infinite tak counting karta hai.
# Isse rokne ke liye break ya islice use karna padta hai.

import itertools
counter = itertools.count(5)

for number in counter:
    print(number, end=" ")
    if number == 10:
        break

# Output: 5 6 7 8 9 10


# count() with step

import itertools
counter = itertools.count(0, 2)

for number in counter:
    print(number, end=" ")
    if number == 10:
        break

# Output: 0 2 4 6 8 10


# 2. cycle()
# Ek sequence ko baar-baar (infinite) repeat karta hai.

import itertools
colors = itertools.cycle(["red", "green", "blue"])

for i, color in enumerate(colors):
    print(color, end=" ")
    if i == 5:
        break

# Output: red green blue red green blue


# 3. repeat()
# Ek value ko N baar repeat karta hai.

import itertools
result = list(itertools.repeat("Hello", 3))
print(result)   # Output: ['Hello', 'Hello', 'Hello']

# repeat() with map (squares of a fixed number)
squares = list(map(pow, [2, 3, 4], itertools.repeat(2)))
print(squares)   # Output: [4, 9, 16]  (2^2, 3^2, 4^2)


# ============================================================
# 4. permutations()
# ============================================================

# Sabhi possible arrangements (order MATTER karta hai)
# Useful in:
# - Password/arrangement problems
# - DSA backtracking problems

import itertools
items = ["A", "B", "C"]

perm = list(itertools.permutations(items))
print(perm)

# Output:
# [('A', 'B', 'C'), ('A', 'C', 'B'), ('B', 'A', 'C'),
#  ('B', 'C', 'A'), ('C', 'A', 'B'), ('C', 'B', 'A')]


# permutations with fixed length

import itertools
items = ["A", "B", "C"]

perm = list(itertools.permutations(items, 2))
print(perm)

# Output:
# [('A', 'B'), ('A', 'C'), ('B', 'A'),
#  ('B', 'C'), ('C', 'A'), ('C', 'B')]


# ============================================================
# 5. combinations()
# ============================================================

# Sabhi possible selections (order MATTER NAHI karta)
# Useful in:
# - Selection problems
# - Lottery/team selection type problems

import itertools
items = ["A", "B", "C"]

comb = list(itertools.combinations(items, 2))
print(comb)

# Output:
# [('A', 'B'), ('A', 'C'), ('B', 'C')]


# 6. combinations_with_replacement()
# Combinations jisme same element repeat ho sakta hai.

import itertools
items = ["A", "B", "C"]

comb = list(itertools.combinations_with_replacement(items, 2))
print(comb)

# Output:
# [('A', 'A'), ('A', 'B'), ('A', 'C'),
#  ('B', 'B'), ('B', 'C'), ('C', 'C')]


# Permutations vs Combinations
# permutations: (A, B) aur (B, A) dono alag maane jaate hain
# combinations: (A, B) aur (B, A) same maane jaate hain


# ============================================================
# 7. product()
# ============================================================

# Cartesian product nikalta hai (jaise nested for loops).
# Useful in:
# - Sabhi possible combinations of multiple lists
# - Grid/matrix type problems

import itertools
colors = ["Red", "Blue"]
sizes = ["S", "M"]

result = list(itertools.product(colors, sizes))
print(result)

# Output:
# [('Red', 'S'), ('Red', 'M'), ('Blue', 'S'), ('Blue', 'M')]


# product with repeat (jaise binary numbers banana)

import itertools
result = list(itertools.product([0, 1], repeat=3))
print(result)

# Output:
# [(0,0,0), (0,0,1), (0,1,0), (0,1,1),
#  (1,0,0), (1,0,1), (1,1,0), (1,1,1)]


# ============================================================
# 8. chain()
# ============================================================

# Multiple iterables (lists/tuples) ko ek single iterable me jodta hai.
# Useful in:
# - Multiple lists ko ek sath loop karne ke liye

import itertools
list1 = [1, 2, 3]
list2 = [4, 5, 6]

result = list(itertools.chain(list1, list2))
print(result)   # Output: [1, 2, 3, 4, 5, 6]


# ============================================================
# 9. groupby()
# ============================================================

# Consecutive (lagatar aane wale) same elements ko group karta hai.
# IMPORTANT: groupby sirf CONSECUTIVE same elements ko group karta hai,
# isliye data usually pehle sort kiya jata hai.

import itertools
numbers = [1, 1, 2, 2, 2, 3, 1, 1]

for key, group in itertools.groupby(numbers):
    print(key, "->", list(group))

# Output:
# 1 -> [1, 1]
# 2 -> [2, 2, 2]
# 3 -> [3]
# 1 -> [1, 1]
# (last wala 1 alag group hai kyunki beech me 3 aa gaya)


# groupby with sorted data + key function

import itertools
students = [
    {"name": "Ankit", "branch": "CSE"},
    {"name": "Rahul", "branch": "CSE"},
    {"name": "Aman", "branch": "ECE"},
]

students.sort(key=lambda s: s["branch"])

for branch, group in itertools.groupby(students, key=lambda s: s["branch"]):
    print(branch, "->", [s["name"] for s in group])

# Output:
# CSE -> ['Ankit', 'Rahul']
# ECE -> ['Aman']


# ============================================================
# 10. accumulate()
# ============================================================

# Running total (cumulative sum) banata hai.
# Useful in:
# - Prefix sum problems (DSA)
# - Running balance/total calculations

import itertools
numbers = [1, 2, 3, 4, 5]

result = list(itertools.accumulate(numbers))
print(result)   # Output: [1, 3, 6, 10, 15]


# accumulate with custom function (e.g., product)

import itertools
import operator

numbers = [1, 2, 3, 4]
result = list(itertools.accumulate(numbers, operator.mul))
print(result)   # Output: [1, 2, 6, 24]


# ============================================================
# Real DSA Example 1: All Subsets of a Set (Power Set)
# ============================================================

import itertools

def power_set(items):
    result = []
    for r in range(len(items) + 1):
        result.extend(itertools.combinations(items, r))
    return result

items = ["A", "B", "C"]
print(power_set(items))

# Output:
# [(), ('A',), ('B',), ('C',), ('A', 'B'),
#  ('A', 'C'), ('B', 'C'), ('A', 'B', 'C')]


# ============================================================
# Real DSA Example 2: Prefix Sum using accumulate
# ============================================================

import itertools
numbers = [2, 4, 6, 8]
prefix_sum = list(itertools.accumulate(numbers))
print(prefix_sum)   # Output: [2, 6, 12, 20]


# ============================================================
# Real DSA Example 3: All Possible Passwords (product)
# ============================================================

import itertools
characters = "AB"
length = 2

passwords = list(itertools.product(characters, repeat=length))
print(passwords)

# Output:
# [('A', 'A'), ('A', 'B'), ('B', 'A'), ('B', 'B')]


# ============================================================
# Quick Comparison
# ============================================================

# count()          -> Infinite counting
# cycle()          -> Infinite repeat of a sequence
# repeat()         -> Repeat a value N times
# permutations()   -> All arrangements (order matters)
# combinations()   -> All selections (order doesn't matter)
# product()        -> Cartesian product (nested loops)
# chain()          -> Join multiple iterables
# groupby()        -> Group consecutive same elements
# accumulate()     -> Running/cumulative total


# ============================================================
# Most Important itertools Use-Cases for DSA
# ============================================================

#                     itertools
#                         |
#        +----------------+-----------------+
#        |                |                 |
#  permutations/      product/chain/     accumulate/
#  combinations       groupby            count/cycle
#        |                |                 |
#  Backtracking      Combination         Prefix Sum
#  Password Gen      Grouping Data       Repeating Patterns


# ============================================================
# Quick Revision
# ============================================================

# permutations()
#     -> Order matters, all arrangements
#
# combinations()
#     -> Order doesn't matter, all selections
#
# product()
#     -> Cartesian product (nested loop replacement)
#
# chain()
#     -> Combine multiple iterables into one
#
# groupby()
#     -> Group consecutive same elements
#
# accumulate()
#     -> Cumulative/running total


# ============================================================
# Easy Memory Trick
# ============================================================

# permutations  -> "ORDER MATTERS"
# combinations  -> "ORDER DOESN'T MATTER"
# product       -> "NESTED LOOP"
# chain         -> "JOIN LISTS"
# groupby       -> "GROUP SAME"
# accumulate    -> "RUNNING TOTAL"
