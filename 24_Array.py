# DSA: Array (Deep Dive) - Initialization, Implementation, Use Cases, Important Questions

# Array ek LINEAR data structure hai jisme elements CONTIGUOUS
# (lagatar) memory locations me store hote hain.
# Python me "list" hi array ki tarah use hota hai (dynamic array),
# lekin fixed-size, type-specific array ke liye "array" module
# aur "numpy" bhi available hain.


# ============================================================
# PART 1: Array Kya Hai? (Concept + Memory)
# ============================================================

# - Same type ke elements, ek continuous memory block me store hote hain
# - Har element ka INDEX hota hai (0 se start hota hai Python me)
# - Index se access karna O(1) hota hai (direct memory address calculate ho jata hai)
# - Size fix hoti hai TRUE arrays me (C/Java jaisi languages me),
#   lekin Python ki "list" DYNAMIC hoti hai (size khud badhti/ghat ti hai)

#   Index:    0    1    2    3    4
#   Array: [ 10 | 20 | 30 | 40 | 50 ]

# Important: Python me "list" technically ek Dynamic Array hai
# (internally resize hota hai jab capacity full ho jati hai)


# ============================================================
# PART 2: Array/List Initialize Karne Ke SABHI Tarike
# ============================================================

# 1. Empty list
arr1 = []
arr2 = list()
print(arr1, arr2)   # Output: [] []


# 2. Direct values ke sath
arr3 = [10, 20, 30, 40]
print(arr3)   # Output: [10, 20, 30, 40]


# 3. Fixed size ka array, sab same default value ke sath
arr4 = [0] * 5
print(arr4)   # Output: [0, 0, 0, 0, 0]

arr5 = [-1] * 3
print(arr5)   # Output: [-1, -1, -1]


# 4. List comprehension se
arr6 = [i for i in range(5)]
print(arr6)   # Output: [0, 1, 2, 3, 4]

arr7 = [i * i for i in range(5)]
print(arr7)   # Output: [0, 1, 4, 9, 16]


# 5. range() ko list me convert karke
arr8 = list(range(1, 10, 2))
print(arr8)   # Output: [1, 3, 5, 7, 9]


# 6. Input se list banana (competitive programming me common)
arr9 = list(map(int, input().split()))
# Example input: "1 2 3 4 5" -> Output: [1, 2, 3, 4, 5]


# 7. 2D Array (Matrix) initialize karna - IMPORTANT (common mistake yahan hoti hai)

# GALAT tarika (sabhi rows SAME memory reference share karti hain):
wrong_matrix = [[0] * 3] * 3
wrong_matrix[0][0] = 99
print(wrong_matrix)   
# Output: [[99, 0, 0], [99, 0, 0], [99, 0, 0]]
# Dekho - sirf [0][0] change kiya tha, lekin SAARI rows change ho gayi!
# Kyunki [0]*3 ek hi list object hai, jo 3 baar REFERENCE hua hai

# SAHI tarika (list comprehension se, har row ALAG object banta hai):
correct_matrix = [[0] * 3 for _ in range(3)]
correct_matrix[0][0] = 99
print(correct_matrix)   
# Output: [[99, 0, 0], [0, 0, 0], [0, 0, 0]]  (sirf ek row change hui - SAHI)


# 8. array module se (fixed type array - memory efficient)

from array import array
int_array = array('i', [1, 2, 3, 4])   # 'i' matlab signed integer type
print(int_array)   # Output: array('i', [1, 2, 3, 4])

# array module list se zyada memory-efficient hota hai kyunki
# ye SIRF EK type ke elements allow karta hai (jaise C array)


# 9. numpy se (bahut common data science/DSA me)

import numpy as np
np_array = np.array([1, 2, 3, 4])
np_zeros = np.zeros(5)          # [0. 0. 0. 0. 0.]
np_ones = np.ones(5)            # [1. 1. 1. 1. 1.]
np_range = np.arange(0, 10, 2)  # [0 2 4 6 8]


# ============================================================
# PART 3: Array/List ke Basic Operations (Implementation)
# ============================================================

arr = [10, 20, 30, 40, 50]

# Access (Indexing) - O(1)
print(arr[0])    # Output: 10
print(arr[-1])   # Output: 50 (negative indexing - last element)

# Traversal - O(n)
for element in arr:
    print(element, end=" ")
# Output: 10 20 30 40 50

# Insert at END - O(1) amortized
arr.append(60)
print(arr)   # Output: [10, 20, 30, 40, 50, 60]

# Insert at SPECIFIC index - O(n) (kyunki baaki elements shift hote hain)
arr.insert(2, 99)
print(arr)   # Output: [10, 20, 99, 30, 40, 50, 60]

# Delete by VALUE - O(n)
arr.remove(99)
print(arr)   # Output: [10, 20, 30, 40, 50, 60]

# Delete by INDEX - O(n)
arr.pop(0)
print(arr)   # Output: [20, 30, 40, 50, 60]

# Delete LAST element - O(1)
arr.pop()
print(arr)   # Output: [20, 30, 40, 50]

# Search (Linear Search) - O(n)
print(30 in arr)          # Output: True
print(arr.index(30))      # Output: 1

# Update element - O(1)
arr[0] = 100
print(arr)   # Output: [100, 30, 40, 50]

# Slicing - O(k) (k = slice size)
print(arr[1:3])    # Output: [30, 40]

# Reverse - O(n)
arr.reverse()
print(arr)   # Output: [50, 40, 30, 100]

# Sort - O(n log n)
arr.sort()
print(arr)   # Output: [30, 40, 50, 100]

# Length - O(1)
print(len(arr))   # Output: 4


# ============================================================
# PART 4: Custom Array Class Implementation (From Scratch - Interview Style)
# ============================================================

# Interviews me kabhi kabhi pucha jata hai "apna khud ka Array
# implement karo" - taaki resize logic samajh aaye (dynamic array
# internally kaise kaam karta hai).

class MyArray:
    def __init__(self, capacity=4):
        self.capacity = capacity
        self.length = 0
        self.array = [None] * self.capacity

    def __str__(self):
        return str(self.array[:self.length])

    def append(self, value):
        if self.length == self.capacity:
            self._resize()
        self.array[self.length] = value
        self.length += 1

    def _resize(self):
        # Jab array full ho jaye, to naya DOUBLE size ka array banao
        self.capacity *= 2
        new_array = [None] * self.capacity
        for i in range(self.length):
            new_array[i] = self.array[i]
        self.array = new_array

    def get(self, index):
        if 0 <= index < self.length:
            return self.array[index]
        raise IndexError("Index out of range")

    def delete(self, index):
        if 0 <= index < self.length:
            for i in range(index, self.length - 1):
                self.array[i] = self.array[i + 1]
            self.array[self.length - 1] = None
            self.length -= 1
        else:
            raise IndexError("Index out of range")

my_arr = MyArray()
my_arr.append(1)
my_arr.append(2)
my_arr.append(3)
my_arr.append(4)
my_arr.append(5)   # Yaha capacity full hone pe resize hoga (4 -> 8)
print(my_arr)         # Output: [1, 2, 3, 4, 5]
print(my_arr.get(2))  # Output: 3
my_arr.delete(1)
print(my_arr)         # Output: [1, 3, 4, 5]


# ============================================================
# PART 5: Time Complexity Table (BAHUT IMPORTANT - Yaad rakho)
# ============================================================

# Operation              Time Complexity
# ---------------------------------------
# Access by index         O(1)
# Search (unsorted)       O(n)
# Search (sorted/Binary)  O(log n)
# Insert at end           O(1) amortized
# Insert at beginning/mid O(n)
# Delete at end           O(1)
# Delete at beginning/mid O(n)
# Sort                    O(n log n)


# ============================================================
# PART 6: Use Cases (Kab Array/List Use Karein)
# ============================================================

# - Jab index se FAST access chahiye (O(1))
# - Jab data ka size known/predictable ho
# - Matrix/Grid problems (2D arrays)
# - Lookup tables, caching (small fixed data)
# - Sorting/searching algorithms ka base structure
# - Dynamic Programming me (dp array/table banane ke liye)


# ============================================================
# PART 7: Important Array Techniques (Interview me BAHUT common)
# ============================================================

# 1. Two Pointer Technique
def is_palindrome(arr):
    left, right = 0, len(arr) - 1
    while left < right:
        if arr[left] != arr[right]:
            return False
        left += 1
        right -= 1
    return True

print(is_palindrome([1, 2, 3, 2, 1]))   # Output: True


# 2. Sliding Window Technique
def max_sum_subarray(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum
    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]
        max_sum = max(max_sum, window_sum)
    return max_sum

print(max_sum_subarray([1, 4, 2, 10, 2, 3, 1, 0, 20], 4))   # Output: 24


# 3. Prefix Sum Technique
def prefix_sum_array(arr):
    prefix = [0] * len(arr)
    prefix[0] = arr[0]
    for i in range(1, len(arr)):
        prefix[i] = prefix[i - 1] + arr[i]
    return prefix

print(prefix_sum_array([1, 2, 3, 4]))   # Output: [1, 3, 6, 10]


# 4. Kadane's Algorithm - Maximum Subarray Sum
def kadane(arr):
    max_current = max_global = arr[0]
    for i in range(1, len(arr)):
        max_current = max(arr[i], max_current + arr[i])
        max_global = max(max_global, max_current)
    return max_global

print(kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4]))   # Output: 6


# ============================================================
# PART 8: Important Interview Questions (with code)
# ============================================================

# Q1: Find the SECOND LARGEST element in an array
def second_largest(arr):
    first = second = float('-inf')
    for num in arr:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num
    return second

print(second_largest([10, 20, 4, 45, 99]))   # Output: 45


# Q2: Reverse an array IN-PLACE (without extra space)
def reverse_array(arr):
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr

print(reverse_array([1, 2, 3, 4, 5]))   # Output: [5, 4, 3, 2, 1]


# Q3: Find MISSING NUMBER from 1 to N
def find_missing_number(arr, n):
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    return expected_sum - actual_sum

print(find_missing_number([1, 2, 4, 5], 5))   # Output: 3


# Q4: Move all ZEROS to the end (maintaining relative order)
def move_zeros(arr):
    insert_pos = 0
    for num in arr:
        if num != 0:
            arr[insert_pos] = num
            insert_pos += 1
    for i in range(insert_pos, len(arr)):
        arr[i] = 0
    return arr

print(move_zeros([0, 1, 0, 3, 12]))   # Output: [1, 3, 12, 0, 0]


# Q5: Find DUPLICATE elements in array
def find_duplicates(arr):
    seen = set()
    duplicates = set()
    for num in arr:
        if num in seen:
            duplicates.add(num)
        seen.add(num)
    return list(duplicates)

print(find_duplicates([1, 2, 3, 2, 4, 3, 5]))   # Output: [2, 3]


# Q6: Rotate an array by K positions (right rotation)
def rotate_array(arr, k):
    n = len(arr)
    k = k % n   # IMPORTANT: agar k > n ho to mod lagana zaroori hai
    return arr[-k:] + arr[:-k]

print(rotate_array([1, 2, 3, 4, 5], 2))   # Output: [4, 5, 1, 2, 3]


# Q7: Find the INTERSECTION of two arrays
def intersection(arr1, arr2):
    return list(set(arr1) & set(arr2))

print(intersection([1, 2, 2, 1], [2, 2]))   # Output: [2]


# Q8: Merge two SORTED arrays into one sorted array
def merge_sorted_arrays(arr1, arr2):
    result = []
    i = j = 0
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result

print(merge_sorted_arrays([1, 3, 5], [2, 4, 6]))   # Output: [1, 2, 3, 4, 5, 6]


# ============================================================
# PART 9: IMPORTANT POINTS - Mistakes/Gotchas to Remember
# ============================================================

# POINT 1: [[0]*n]*m ek hi row object ko REFERENCE karta hai
#          (2D array banate waqt list comprehension use karo)

# POINT 2: Python list "0-indexed" hoti hai (pehla element index 0 pe hota hai)

# POINT 3: Negative indexing available hai: arr[-1] = last element

# POINT 4: list.append() O(1) amortized hai, lekin list.insert(0, x)
#          O(n) hai - beginning me insert karna EXPENSIVE hai

# POINT 5: Array ROTATION me hamesha "k % n" use karo (agar k array
#          size se bada ho to)

# POINT 6: arr.copy() ya arr[:] SHALLOW copy karta hai. Agar 2D array
#          hai to deepcopy() use karo (copy module se), warna nested
#          lists REFERENCE hi share karengi

import copy
original = [[1, 2], [3, 4]]
shallow = original.copy()
deep = copy.deepcopy(original)

shallow[0][0] = 99
print(original)   # Output: [[99, 2], [3, 4]]  (shallow copy ne original bhi badal diya!)

# POINT 7: Array me searching agar SORTED hai to Binary Search use karo
#          (O(log n)), Linear Search (O(n)) mat use karo


# ============================================================
# Quick Revision
# ============================================================

# Array/List
#     -> Contiguous memory me store hone wale elements, index-based access
#
# Initialization
#     -> [], [1,2,3], [0]*n, list comprehension, array module, numpy
#
# Access
#     -> O(1) via index
#
# Insert/Delete at end
#     -> O(1) amortized
#
# Insert/Delete at beginning/middle
#     -> O(n) (shifting required)
#
# Common Techniques
#     -> Two Pointer, Sliding Window, Prefix Sum, Kadane's Algorithm


# ============================================================
# Easy Memory Trick
# ============================================================

# Array          -> "CONTIGUOUS MEMORY, FAST INDEX ACCESS"
# Insert/Delete end -> "FAST (O(1))"
# Insert/Delete middle -> "SLOW (O(n)) - SHIFTING NEEDED"
# 2D array trap   -> "USE LIST COMPREHENSION, NOT [[0]*n]*m"
# Rotation        -> "ALWAYS DO k % n"
