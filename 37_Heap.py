# DSA: Heap (Deep Dive) - Types, Implementation, Algorithms, Interview Questions

# Heap ek SPECIAL TREE-BASED data structure hai jo ek COMPLETE
# BINARY TREE hota hai, aur ek EXTRA property follow karta hai
# jise "HEAP PROPERTY" kehte hain.
#
# Ye Trees module ka hi ek SPECIAL CASE hai, lekin itna important
# hai ki isko ALAG SE deeply samajhna zaroori hai.


# ============================================================
# PART 1: Heap Kya Hai? (Concept)
# ============================================================

# COMPLETE BINARY TREE ka matlab: saari levels BHARI hon,
# sirf LAST level LEFT se bhari ho (Trees file me ye already cover kiya tha)

# HEAP PROPERTY 2 type ki hoti hai:
# 1. MIN-HEAP -> Har PARENT apne CHILDREN se CHHOTA (ya barabar) hota hai
#                Root = SABSE CHHOTA element
# 2. MAX-HEAP -> Har PARENT apne CHILDREN se BADA (ya barabar) hota hai
#                Root = SABSE BADA element

#         MIN-HEAP                    MAX-HEAP
#            1                            9
#          /   \                        /   \
#         3     5                      7     8
#        / \   /                      / \   /
#       4   8 6                      3   5 6

# IMPORTANT: Heap SORTED NAHI hota (jaise BST hota hai) -
# sirf PARENT-CHILD relationship follow hota hai, SIBLINGS ka koi
# order define nahi hota


# ============================================================
# PART 2: Heap ko ARRAY me kaise Represent karte hain (BAHUT IMPORTANT)
# ============================================================

# Heap ek COMPLETE tree hota hai, isliye ise LINKED structure
# (Node class) ki jagah SEEDHA ARRAY me store kar sakte hain -
# bina kisi pointer/reference ke! Ye heap ka SABSE BADA FAYDA hai.

# Agar kisi element ka index "i" hai (0-indexed array me), to:
# - LEFT child ka index    = 2*i + 1
# - RIGHT child ka index   = 2*i + 2
# - PARENT ka index         = (i - 1) // 2

#            Array: [1, 3, 5, 4, 8, 6]
#            Index:  0  1  2  3  4  5

#                     1(0)
#                   /      \
#                 3(1)     5(2)
#                /   \     /
#              4(3) 8(4) 6(5)

# Verify: index 1 (value 3) ka left child = 2*1+1 = 3 (value 4) -> SAHI
#         index 1 (value 3) ka parent = (1-1)//2 = 0 (value 1) -> SAHI


# ============================================================
# PART 3: TYPES OF HEAPS
# ============================================================

'''
HEAP
│
├── 1. Binary Heap          -> Har node ke max 2 children (MOST COMMON)
│   ├── Min-Heap             -> Root = minimum element
│   └── Max-Heap             -> Root = maximum element
│
├── 2. Binomial Heap         -> Multiple "binomial trees" ka collection,
│                                 MERGE operation FAST hota hai (O(log n))
│
├── 3. Fibonacci Heap        -> Advanced version, DECREASE-KEY operation
│                                 O(1) amortized (Dijkstra's Algorithm ko
│                                 optimize karne ke liye use hota hai)
│
└── 4. D-ary Heap            -> Har node ke D children (Binary Heap D=2 ka
                                  special case hai). D badhane se INSERT
                                  fast hota hai, lekin EXTRACT slow
'''

# NOTE: Interview/practical use me 99% "Binary Heap" (Min/Max) hi kaam
# aata hai. Binomial/Fibonacci Heap sirf ADVANCED algorithms (Fibonacci
# Heap Dijkstra ko O(E + V log V) tak optimize karta hai) me kaam aate hain.


# ============================================================
# PART 4: Min-Heap - Manual/From-Scratch Implementation
# ============================================================

class MinHeap:
    def __init__(self):
        self.heap = []

    def parent(self, i):
        return (i - 1) // 2

    def left_child(self, i):
        return 2 * i + 1

    def right_child(self, i):
        return 2 * i + 2

    def insert(self, value):
        # 1. Array ke END me daal do
        self.heap.append(value)
        # 2. "Heapify UP" karo (parent se compare karke upar bubble karo)
        self._heapify_up(len(self.heap) - 1)

    def _heapify_up(self, index):
        while index > 0 and self.heap[self.parent(index)] > self.heap[index]:
            parent_index = self.parent(index)
            self.heap[index], self.heap[parent_index] = self.heap[parent_index], self.heap[index]
            index = parent_index

    def extract_min(self):
        if not self.heap:
            raise IndexError("Heap is empty")
        min_value = self.heap[0]
        last_value = self.heap.pop()
        if self.heap:
            self.heap[0] = last_value
            self._heapify_down(0)
        return min_value

    def _heapify_down(self, index):
        smallest = index
        left = self.left_child(index)
        right = self.right_child(index)

        if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
            smallest = left
        if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
            smallest = right

        if smallest != index:
            self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
            self._heapify_down(smallest)

    def peek(self):
        if not self.heap:
            raise IndexError("Heap is empty")
        return self.heap[0]

    def size(self):
        return len(self.heap)


min_heap = MinHeap()
for val in [5, 3, 8, 1, 9, 2]:
    min_heap.insert(val)

print(min_heap.heap)          # Output: [1, 3, 2, 5, 9, 8] (heap property maintain, sorted NAHI)
print(min_heap.peek())        # Output: 1
print(min_heap.extract_min())  # Output: 1
print(min_heap.heap)          # Output: [2, 3, 8, 5, 9]


# ============================================================
# PART 5: Max-Heap - Manual Implementation (bas comparison ulta)
# ============================================================

class MaxHeap:
    def __init__(self):
        self.heap = []

    def parent(self, i):
        return (i - 1) // 2

    def left_child(self, i):
        return 2 * i + 1

    def right_child(self, i):
        return 2 * i + 2

    def insert(self, value):
        self.heap.append(value)
        self._heapify_up(len(self.heap) - 1)

    def _heapify_up(self, index):
        while index > 0 and self.heap[self.parent(index)] < self.heap[index]:
            parent_index = self.parent(index)
            self.heap[index], self.heap[parent_index] = self.heap[parent_index], self.heap[index]
            index = parent_index

    def extract_max(self):
        if not self.heap:
            raise IndexError("Heap is empty")
        max_value = self.heap[0]
        last_value = self.heap.pop()
        if self.heap:
            self.heap[0] = last_value
            self._heapify_down(0)
        return max_value

    def _heapify_down(self, index):
        largest = index
        left = self.left_child(index)
        right = self.right_child(index)

        if left < len(self.heap) and self.heap[left] > self.heap[largest]:
            largest = left
        if right < len(self.heap) and self.heap[right] > self.heap[largest]:
            largest = right

        if largest != index:
            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            self._heapify_down(largest)

max_heap = MaxHeap()
for val in [5, 3, 8, 1, 9, 2]:
    max_heap.insert(val)

print(max_heap.heap)           # Output: [9, 5, 8, 1, 3, 2]
print(max_heap.extract_max())   # Output: 9


# ============================================================
# PART 6: BUILD HEAP from an existing array (Heapify - O(n), NOT O(n log n)!)
# ============================================================

# Agar hum ek EXISTING array ko heap me convert karna chahein,
# to har element ko ONE-BY-ONE insert karna O(n log n) lagega.
# LEKIN "Build Heap" algorithm isse O(n) me kar deta hai -
# (bottom-up approach, LAST non-leaf node se shuru karke upar aate hain)

def heapify_down(arr, n, i):
    smallest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] < arr[smallest]:
        smallest = left
    if right < n and arr[right] < arr[smallest]:
        smallest = right

    if smallest != i:
        arr[i], arr[smallest] = arr[smallest], arr[i]
        heapify_down(arr, n, smallest)

def build_min_heap(arr):
    n = len(arr)
    # LAST non-leaf node = n//2 - 1 se SHURU karke ROOT tak jao
    for i in range(n // 2 - 1, -1, -1):
        heapify_down(arr, n, i)
    return arr

print(build_min_heap([9, 4, 7, 1, -2, 6, 5]))
# Output: [-2, 1, 5, 4, 9, 6, 7] (Min-Heap property satisfy karta hai)

# WHY O(n) and not O(n log n)?
# Kyunki NEECHE ke nodes (jyada hote hain) ko heapify karne me KAM
# height traverse karni padti hai. Mathematical analysis se pata
# chalta hai total work O(n) hi aata hai - ye INTERVIEW me pucha
# jane wala IMPORTANT concept hai.


# ============================================================
# PART 7: Python's Built-in heapq Module (RECOMMENDED - already padha)
# ============================================================

# Real projects/competitive programming me KHUD heap implement
# karne ki zaroorat NAHI - Python ka heapq module use karo
# (ye by default MIN-HEAP deta hai)

import heapq

nums = [5, 3, 8, 1, 9, 2]
heapq.heapify(nums)              # O(n) - in-place min-heap bana deta hai
print(nums)                        # Output: [1, 3, 2, 5, 9, 8]

heapq.heappush(nums, 0)
print(nums)                        # Output: [0, 1, 2, 5, 9, 8, 3]

print(heapq.heappop(nums))        # Output: 0 (sabse chhota)

# MAX-HEAP banane ke liye NEGATIVE trick (heapq module file me detail se cover kiya tha)
max_heap_sim = []
for num in [5, 3, 8, 1, 9]:
    heapq.heappush(max_heap_sim, -num)
print(-max_heap_sim[0])   # Output: 9 (sabse bada)


# ============================================================
# PART 8: Time Complexity Table
# ============================================================

# Operation           Time Complexity
# --------------------------------------
# Insert                O(log n)
# Extract Min/Max        O(log n)
# Peek (Min/Max)          O(1)
# Build Heap (array se)    O(n)
# Heapify (single call)     O(log n)
# Search (specific value)   O(n)  <- Heap SEARCHING ke liye acha NAHI hai!
# Delete (specific value)    O(n) (dhundhna O(n), phir extract O(log n))


# ============================================================
# PART 9: Use Cases (Kab Heap Use Karein)
# ============================================================

# - PRIORITY QUEUE implementation (task scheduling, jaha "sabse urgent
#   pehle" chahiye)
# - Kth Largest/Smallest Element nikalna (poore array ko sort karne
#   ki zaroorat NAHI)
# - Dijkstra's Algorithm (shortest path) - MIN-HEAP se next closest
#   vertex FAST milta hai
# - Prim's Algorithm (Minimum Spanning Tree)
# - Heap Sort (guaranteed O(n log n), O(1) space)
# - MEDIAN maintain karna ek DATA STREAM me (Two Heaps technique)
# - Merge K Sorted Lists/Arrays
# - Huffman Coding (Data Compression algorithm)
# - Load Balancing (jo server sabse KAM busy hai, use PEHLE assign karna)


# ============================================================
# PART 10: Important Interview Questions (with code)
# ============================================================

# Q1: Kth Largest Element in an Array
import heapq

def kth_largest(arr, k):
    # APPROACH 1: Min-Heap of size K (O(n log k) - BEST for large arrays)
    min_heap = arr[:k]
    heapq.heapify(min_heap)
    for num in arr[k:]:
        if num > min_heap[0]:
            heapq.heapreplace(min_heap, num)   # pop + push ek sath
    return min_heap[0]

print(kth_largest([3, 2, 1, 5, 6, 4], 2))   # Output: 5

# NOTE: heapq.nlargest(k, arr)[-1] bhi kaam karega, lekin agar array
# BAHUT bada hai aur k CHHOTA hai, to Min-Heap of size K approach
# MEMORY-EFFICIENT hai (O(k) space instead of O(n))


# Q2: Merge K Sorted Lists (Heap-based approach)
def merge_k_sorted_lists(lists):
    min_heap = []
    result = []

    # Har list ka PEHLA element heap me daalo (value, list_index, element_index)
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(min_heap, (lst[0], i, 0))

    while min_heap:
        value, list_idx, elem_idx = heapq.heappop(min_heap)
        result.append(value)
        if elem_idx + 1 < len(lists[list_idx]):
            next_value = lists[list_idx][elem_idx + 1]
            heapq.heappush(min_heap, (next_value, list_idx, elem_idx + 1))

    return result

lists_to_merge = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
print(merge_k_sorted_lists(lists_to_merge))
# Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]


# Q3: Find Median from a Data Stream (TWO HEAPS technique - VERY IMPORTANT)
class MedianFinder:
    def __init__(self):
        self.small_half = []   # MAX-HEAP (negative values se simulate) - chhote elements
        self.large_half = []   # MIN-HEAP - bade elements

    def add_num(self, num):
        # Pehle small_half (max-heap) me daalo
        heapq.heappush(self.small_half, -num)

        # Ensure: small_half ka MAXIMUM <= large_half ka MINIMUM
        heapq.heappush(self.large_half, -heapq.heappop(self.small_half))

        # Balance sizes: small_half ko large_half se ek zyada ya barabar rakho
        if len(self.large_half) > len(self.small_half):
            heapq.heappush(self.small_half, -heapq.heappop(self.large_half))

    def find_median(self):
        if len(self.small_half) > len(self.large_half):
            return -self.small_half[0]
        return (-self.small_half[0] + self.large_half[0]) / 2

mf = MedianFinder()
for num in [5, 15, 1, 3]:
    mf.add_num(num)
    print(mf.find_median())
# Output:
# 5
# 10.0
# 5
# 4.0


# Q4: Top K Frequent Elements
from collections import Counter

def top_k_frequent(arr, k):
    freq = Counter(arr)
    return heapq.nlargest(k, freq.keys(), key=freq.get)

print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))   # Output: [1, 2]


# Q5: Task Scheduler (CPU tasks with cooldown period - Heap based Greedy)
from collections import deque
def least_interval(tasks, n):
    freq = Counter(tasks)
    max_heap = [-count for count in freq.values()]
    heapq.heapify(max_heap)

    time = 0
    queue = deque()   # (release_time, count)

    while max_heap or queue:
        time += 1
        if max_heap:
            count = 1 + heapq.heappop(max_heap)   # count negative hai, isliye 1+ karo
            if count:
                queue.append((time + n, count))
        if queue and queue[0][0] == time:
            heapq.heappush(max_heap, queue.popleft()[1])

    return time

print(least_interval(["A","A","A","B","B","B"], 2))   # Output: 8


# Q6: Connect Ropes with Minimum Cost (Greedy + Min-Heap)
def min_cost_to_connect_ropes(ropes):
    heapq.heapify(ropes)
    total_cost = 0

    while len(ropes) > 1:
        first = heapq.heappop(ropes)
        second = heapq.heappop(ropes)
        cost = first + second
        total_cost += cost
        heapq.heappush(ropes, cost)

    return total_cost

print(min_cost_to_connect_ropes([4, 3, 2, 6]))   # Output: 29


# Q7: K Closest Points to Origin
def k_closest_points(points, k):
    return heapq.nsmallest(k, points, key=lambda p: p[0]**2 + p[1]**2)

print(k_closest_points([(1,3), (-2,2), (5,8), (0,1)], 2))
# Output: [(0, 1), (-2, 2)]


# ============================================================
# PART 11: Heap Sort (Heap ka DIRECT APPLICATION - Sorting file me bhi tha)
# ============================================================

def heap_sort(arr):
    n = len(arr)

    # Step 1: Max-Heap banao (O(n))
    for i in range(n // 2 - 1, -1, -1):
        heapify_down_max(arr, n, i)

    # Step 2: Root (max) ko end me daalo, heap size ghatao, fir se heapify
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify_down_max(arr, i, 0)

    return arr

def heapify_down_max(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify_down_max(arr, n, largest)

print(heap_sort([12, 11, 13, 5, 6, 7]))   # Output: [5, 6, 7, 11, 12, 13]


# ============================================================
# PART 12: IMPORTANT POINTS - Mistakes/Gotchas to Remember
# ============================================================

# POINT 1: Heap SORTED NAHI hota - sirf ROOT guaranteed minimum/maximum
#          hota hai. Beech ke elements ka koi fix order NAHI hota
#          (BST se ye CONFUSE mat karna)

# POINT 2: Python ka heapq HAMESHA MIN-HEAP deta hai. Max-Heap ke liye
#          NEGATIVE values ka trick use karna padta hai

# POINT 3: "Build Heap" from EXISTING array O(n) hai, lekin ELEMENT
#          BY ELEMENT insert karna O(n log n) hai - dono me FARAK hai!

# POINT 4: Heap me SEARCHING O(n) hai (BST jaisa O(log n) NAHI) -
#          isliye Heap "kisi specific value dhundhne" ke liye acha
#          data structure NAHI hai, sirf MIN/MAX ke liye fast hai

# POINT 5: "Two Heaps" technique (Median Finder jaisi problems me)
#          BAHUT IMPORTANT PATTERN hai - ek Max-Heap (chhote half ke
#          liye) aur ek Min-Heap (bade half ke liye) use hoti hai

# POINT 6: Kth Largest Element ke liye Min-Heap of SIZE K use karo
#          (O(n log k)), na ki poora array heapify karke k baar pop
#          karo (O(n + k log n)) - chhote k ke liye pehla approach BEHTAR


# ============================================================
# Quick Revision
# ============================================================

# Heap
#     -> Complete Binary Tree + Heap Property (Min or Max)
#
# Array Representation
#     -> left = 2i+1, right = 2i+2, parent = (i-1)//2
#
# Types
#     -> Min-Heap (root=smallest), Max-Heap (root=largest),
#        Binomial Heap, Fibonacci Heap (advanced)
#
# Key Operations
#     -> insert O(log n), extract-min/max O(log n), peek O(1),
#        build-heap from array O(n)
#
# Important Patterns
#     -> Kth Largest/Smallest (heap of size k), Two Heaps (median),
#        Merge K Sorted Lists, Priority Queue based Greedy algorithms


# ============================================================
# Easy Memory Trick
# ============================================================

# Min-Heap           -> "SMALLEST ON TOP"
# Max-Heap           -> "LARGEST ON TOP"
# Array Formula       -> "2i+1 LEFT, 2i+2 RIGHT, (i-1)//2 PARENT"
# Build Heap          -> "O(n), NOT O(n log n)"
# Two Heaps (Median)  -> "MAX-HEAP FOR SMALL HALF, MIN-HEAP FOR BIG HALF"
# Kth Largest         -> "MIN-HEAP OF SIZE K"
