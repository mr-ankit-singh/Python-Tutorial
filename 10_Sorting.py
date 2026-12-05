# DSA: Sorting Algorithms (Deep Dive) - Brute Force vs Optimized, Implementation, Use Cases

# SORTING ALGORITHMS
# │
# ├── 1. Comparison-Based Sorting
# │   │
# │   ├── Bubble Sort ⭐
# │   ├── Selection Sort ⭐
# │   ├── Insertion Sort ⭐⭐⭐
# │   ├── Merge Sort ⭐⭐⭐⭐⭐
# │   ├── Quick Sort ⭐⭐⭐⭐⭐
# │   ├── Heap Sort ⭐⭐⭐⭐
# │   ├── Shell Sort ⭐⭐
# │   ├── Cocktail Shaker Sort ⭐
# │   ├── Comb Sort ⭐
# │   └── Tim Sort ⭐⭐⭐⭐
# │
# ├── 2. Non-Comparison-Based Sorting
# │   │
# │   ├── Counting Sort ⭐⭐⭐
# │   ├── Radix Sort ⭐⭐⭐
# │   └── Bucket Sort ⭐⭐⭐
# │
# └── 3. Hybrid / Specialized Sorting
#     │
#     ├── Intro Sort ⭐⭐
#     ├── Tree Sort ⭐⭐
#     ├── Bitonic Sort ⭐
#     └── Cycle Sort ⭐


# | Algorithm      |       Best |    Average |      Worst |     Space |
# | -------------- | ---------: | ---------: | ---------: | --------: |
# | Bubble Sort    |       O(n) |      O(n²) |      O(n²) |      O(1) |
# | Selection Sort |      O(n²) |      O(n²) |      O(n²) |      O(1) |
# | Insertion Sort |       O(n) |      O(n²) |      O(n²) |      O(1) |
# | Merge Sort     | O(n log n) | O(n log n) | O(n log n) |      O(n) |
# | Quick Sort     | O(n log n) | O(n log n) |      O(n²) | O(log n)* |
# | Heap Sort      | O(n log n) | O(n log n) | O(n log n) |      O(1) |
# | Counting Sort  |     O(n+k) |     O(n+k) |     O(n+k) |      O(k) |
# | Radix Sort     |  O(d(n+k)) |  O(d(n+k)) |  O(d(n+k)) |    O(n+k) |
# | Bucket Sort    |     O(n+k) |     O(n+k) |      O(n²) |    O(n+k) |
# | Tim Sort       |       O(n) | O(n log n) | O(n log n) |      O(n) |


# ============================================================
# GENERAL APPROACH: BRUTE FORCE se OPTIMIZED tak kaise sochein
# ============================================================

# Sorting me BRUTE FORCE ka matlab hota hai:
# "Har element ko baaki SABSE compare karo, jab tak sab sahi jagah na aa jaayen"
# -> Ye hamesha O(n²) approach hoti hai 
# (Bubble, Selection, Insertion sab isi family ke hain)
#
# OPTIMIZED approach ka matlab hota hai:
# "DIVIDE AND CONQUER" (Merge/Quick Sort) ya
# "COMPARISON hi SKIP kar do" (Counting/Radix/Bucket Sort - non-comparison based)
# -> Ye O(n log n) ya kabhi kabhi O(n) tak pahunch jaati hai


# ============================================================
# 1. BUBBLE SORT
# ============================================================

# LOGIC: Baar baar ADJACENT elements ko compare karo, agar galat
# order me hain to SWAP kar do. Har pass me sabse bada element
# "bubble" hoke last me chala jata hai.

# ---- BRUTE FORCE VERSION ----
def bubble_sort_brute(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

print(bubble_sort_brute([5, 1, 4, 2, 8]))   # Output: [1, 2, 4, 5, 8]

# PROBLEM: Agar array PEHLE SE SORTED hai, tab bhi ye poore n² passes
# lagata hai - bekaar mehnat!

# ---- OPTIMIZED VERSION (Early Termination) ----
def bubble_sort_optimized(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break   # Agar ek bhi swap nahi hua, matlab array ALREADY sorted hai
    return arr

print(bubble_sort_optimized([1, 2, 3, 4, 5]))   # Output: [1, 2, 3, 4, 5]
# Best case yaha O(n) ho jata hai (already sorted array ke liye) instead of O(n²)

# USE CASE: Sirf SEEKHNE/samajhne ke liye. Real projects me KABHI use nahi hota.


# ============================================================
# 2. SELECTION SORT
# ============================================================

# LOGIC: Har pass me, BAAKI BACHE array me se MINIMUM element
# dhundo aur use SHURU (current position) me la do.

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

print(selection_sort([64, 25, 12, 22, 11]))   # Output: [11, 12, 22, 25, 64]

# NOTE: Selection Sort ka OPTIMIZE karna mushkil hai kyunki isme
# HAMESHA poore baaki array me minimum dhundhna padta hai -
# best/average/worst SABKA time O(n²) hi rehta hai.
# ISKA EK FAYDA: Bubble/Insertion se KAM SWAPS karta hai (max n swaps),
# isliye jab "swap operation EXPENSIVE" ho (jaise flash memory writes),
# tab Selection Sort useful ho sakta hai.

# USE CASE: Jab swaps ki cost bahut zyada ho, comparisons ki nahi.


# ============================================================
# 3. INSERTION SORT
# ============================================================

# LOGIC: Cards ko haath me sort karne jaisa - ek ek element uthao,
# aur use SORTED PORTION (left side) me SAHI JAGAH pe insert karo.

# ---- BRUTE FORCE (Shifting se) ----
def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]   # element ko ek position aage shift karo
            j -= 1
        arr[j + 1] = key
    return arr

print(insertion_sort([12, 11, 13, 5, 6]))   # Output: [5, 6, 11, 12, 13]

# YE ALGORITHM PEHLE SE HI THODA OPTIMIZED hai:
# - Best case (already sorted array) me O(n) hota hai (while loop kabhi chalta hi nahi)
# - Chhote arrays (n < ~10-20) ke liye ye Merge/Quick Sort se BHI FAST hota hai
#   kyunki isme overhead (recursion, extra memory) nahi hota
# ISI WAJAH SE: Tim Sort (Python ka built-in sort()) chhoti sub-arrays
# ke liye INTERNALLY Insertion Sort hi use karta hai!

# ---- FURTHER OPTIMIZATION: Binary Insertion Sort ----
# Sahi jagah dhundhne ke liye Linear Search ki jagah BINARY SEARCH use karo
# (comparisons kam ho jaate hain O(log n), lekin shifting phir bhi O(n) hi rehti hai)

import bisect

def binary_insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        pos = bisect.bisect_left(arr, key, 0, i)   # Binary search se position dhundo
        arr = arr[:pos] + [key] + arr[pos:i] + arr[i+1:]
    return arr

print(binary_insertion_sort([12, 11, 13, 5, 6]))   # Output: [5, 6, 11, 12, 13]
# NOTE: Comparisons kam hui, lekin list slicing/shifting O(n) hi hai,
# isliye OVERALL time complexity O(n²) hi rehti hai - sirf comparisons optimize hue

# USE CASE: Chhote datasets, YA jab data STREAM ho raha ho (online algorithm -
# jaise jaise data aata hai, sort karte jao)


# ============================================================
# 4. MERGE SORT (Divide and Conquer - TRUE OPTIMIZATION)
# ============================================================

# LOGIC: Array ko BAAR BAAR aadha karte jao jab tak single elements
# na bach jaayen (wo already "sorted" maane jaate hain), fir unhe
# SORTED order me MERGE karte jao wapas.
#
# YE Bubble/Selection/Insertion ke O(n²) approach se BAHUT ALAG hai -
# ye "DIVIDE AND CONQUER" strategy use karta hai, isliye O(n log n) milta hai.

def merge_sort(arr):
    if len(arr) <= 1:
        return arr   # Base case: 1 ya 0 element already sorted hai

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])     # DIVIDE - left half ko sort karo
    right = merge_sort(arr[mid:])    # DIVIDE - right half ko sort karo

    return merge(left, right)         # CONQUER - dono sorted halves ko merge karo

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

print(merge_sort([38, 27, 43, 3, 9, 82, 10]))   # Output: [3, 9, 10, 27, 38, 43, 82]

# FAYDA: HAMESHA O(n log n) - best/average/worst me bhi (guaranteed)
# STABLE sort hai (equal elements ka original order maintain hota hai)
# NUKSAAN: O(n) EXTRA SPACE lagti hai (naye arrays banane padte hain)

# OPTIMIZATION: In-place merge karke space O(1) kiya ja sakta hai,
# lekin ye implementation BAHUT complex ho jata hai aur time complexity
# bhi kharab ho sakti hai - isliye practically extra space wala version hi use hota hai.

# USE CASE: Jab STABILITY chahiye (jaise multi-key sorting), Linked List
# sorting (kyunki isme random access ki zaroorat nahi), External Sorting
# (bahut bada data jo memory me fit na ho, disk se chunks me sort karna)


# ============================================================
# 5. QUICK SORT (Divide and Conquer - FASTEST in Practice)
# ============================================================

# LOGIC: Ek "PIVOT" element choose karo, array ko PIVOT se CHHOTE
# aur BADE elements me PARTITION karo, fir dono parts ko recursively sort karo.

# ---- BRUTE FORCE VERSION (Extra space use karke - samajhne me easy) ----
def quick_sort_simple(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort_simple(left) + middle + quick_sort_simple(right)

print(quick_sort_simple([10, 7, 8, 9, 1, 5]))   # Output: [1, 5, 7, 8, 9, 10]
# PROBLEM: Har recursive call me NAYI lists (left, middle, right) banti hain
# -> Extra memory O(n) per level lagti hai (in-place nahi hai)


# ---- OPTIMIZED VERSION (In-Place Partitioning - Lomuto Partition Scheme) ----
def quick_sort_inplace(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1

    if low < high:
        pivot_index = partition(arr, low, high)
        quick_sort_inplace(arr, low, pivot_index - 1)
        quick_sort_inplace(arr, pivot_index + 1, high)
    return arr

def partition(arr, low, high):
    pivot = arr[high]   # Last element ko pivot banaya
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

print(quick_sort_inplace([10, 7, 8, 9, 1, 5]))   # Output: [1, 5, 7, 8, 9, 10]
# FAYDA: O(1) extra space (sirf recursion stack lagti hai - O(log n))
# In-place hone ki wajah se PRACTICALLY Quick Sort SABSE FAST maana jata hai

# IMPORTANT PROBLEM: Agar array ALREADY SORTED hai aur hum HAMESHA
# "last element" ko pivot banate hain, to Worst Case O(n²) ho jata hai!
# (kyunki partition hamesha 1 aur n-1 me hi bat jaata hai, balanced nahi hota)

# ---- FURTHER OPTIMIZATION: Random Pivot (Worst case avoid karne ke liye) ----
import random

def quick_sort_random_pivot(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low < high:
        random_index = random.randint(low, high)
        arr[random_index], arr[high] = arr[high], arr[random_index]   # random ko end me le aao
        pivot_index = partition(arr, low, high)
        quick_sort_random_pivot(arr, low, pivot_index - 1)
        quick_sort_random_pivot(arr, pivot_index + 1, high)
    return arr

print(quick_sort_random_pivot([1, 2, 3, 4, 5]))   # Output: [1, 2, 3, 4, 5]
# Random pivot lagane se worst case ki PROBABILITY bahut kam ho jaati hai
# (average case O(n log n) HAMESHA expected hota hai practically)

# USE CASE: General-purpose sorting jab STABILITY zaroori na ho,
# in-memory sorting (large datasets bhi, kyunki O(1) extra space)


# ============================================================
# 6. HEAP SORT
# ============================================================

# LOGIC: Array se ek MAX-HEAP banao (heapify), fir baar baar
# ROOT (maximum element) ko nikal ke END me daalo aur heap ko
# fir se sahi karo (heapify).

def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)   # affected subtree ko fir se heapify karo

def heap_sort(arr):
    n = len(arr)

    # Max-Heap banao (bottom-up approach - O(n))
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Ek ek karke elements nikalo aur end me daalo
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]   # root (max) ko end me le jao
        heapify(arr, i, 0)                 # baaki heap ko fix karo

    return arr

print(heap_sort([12, 11, 13, 5, 6, 7]))   # Output: [5, 6, 7, 11, 12, 13]

# FAYDA: O(1) EXTRA SPACE (in-place hai) + guaranteed O(n log n) (Quick Sort
# jaisa worst case O(n²) nahi hota) - dono ka best combination
# NUKSAAN: Merge Sort jitna FAST practically nahi hota (cache-unfriendly),
# aur STABLE nahi hai (equal elements ka order badal sakta hai)

# NOTE: Ye upar wala module 13 (heapq) me jo Python built-in heapq tha,
# usi CONCEPT ka manual/from-scratch implementation hai

# USE CASE: Jab O(1) space aur GUARANTEED O(n log n) chahiye ho
# (worst case matter karta ho), "Kth largest/smallest element" jaisi
# problems, Priority Queue implementation


# ============================================================
# 7. SHELL SORT (Insertion Sort ka OPTIMIZATION)
# ============================================================

# LOGIC: Insertion Sort me problem ye hai ki agar chhota element
# BAHUT DOOR (far) piche hai, to use sahi jagah lane me bahut
# saare SHIFTS lagte hain. Shell Sort pehle BADE GAP se elements
# compare karta hai (door door wale elements ko pehle sort karta hai),
# fir gap chhota karte jata hai, jab tak gap=1 (normal insertion sort) na ho jaye.

def shell_sort(arr):
    n = len(arr)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap //= 2

    return arr

print(shell_sort([12, 34, 54, 2, 3]))   # Output: [2, 3, 12, 34, 54]

# FAYDA: Normal Insertion Sort (O(n²)) se BEHTAR - practically O(n^1.3) jaisa
# (exact complexity gap sequence pe depend karta hai)
# USE CASE: Medium-size arrays, jab Merge/Quick Sort ka overhead avoid karna ho


# ============================================================
# 8. COCKTAIL SHAKER SORT (Bubble Sort ka Bidirectional Version)
# ============================================================

# LOGIC: Bubble Sort ki tarah, lekin DONO DIRECTIONS me chalta hai -
# ek pass LEFT to RIGHT, agla pass RIGHT to LEFT.

def cocktail_shaker_sort(arr):
    n = len(arr)
    start, end = 0, n - 1
    swapped = True

    while swapped:
        swapped = False
        for i in range(start, end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
        end -= 1
        swapped = False
        for i in range(end - 1, start - 1, -1):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        start += 1

    return arr

print(cocktail_shaker_sort([5, 1, 4, 2, 8]))   # Output: [1, 2, 4, 5, 8]

# USE CASE: Jab data me "TURTLES" (chhote elements END ki taraf) hon -
# normal Bubble Sort me ye bahut slow hote hain fix hone me,
# Cocktail Sort dono directions se fix karta hai


# ============================================================
# 9. COMB SORT (Bubble Sort ka GAP-based Optimization)
# ============================================================

# LOGIC: Bubble Sort me "adjacent" compare karne ki jagah,
# ek GAP se compare karo (Shell Sort jaisa idea), gap ko
# 1.3 factor se chhota karte jao jab tak gap=1 na ho jaye.

def comb_sort(arr):
    n = len(arr)
    gap = n
    shrink = 1.3
    swapped = True

    while gap > 1 or swapped:
        gap = int(gap / shrink)
        if gap < 1:
            gap = 1
        swapped = False
        for i in range(n - gap):
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                swapped = True

    return arr

print(comb_sort([8, 4, 1, 56, 3, -44, 23, -6, 28, 0]))
# Output: [-44, -6, 0, 1, 3, 4, 8, 23, 28, 56]

# FAYDA: Bubble Sort ki "small values at end" problem solve karta hai,
# practically Bubble Sort se kaafi fast hota hai


# ============================================================
# 10. TIM SORT (Python ka BUILT-IN sort() Algorithm - HYBRID)
# ============================================================

# Tim Sort = Merge Sort + Insertion Sort ka HYBRID (best of both worlds)
# LOGIC:
# 1. Array ko chhote "RUNS" (chunks, usually size 32-64) me todo
# 2. Har chunk ko INSERTION SORT se sort karo (chhote data pe fast hai)
# 3. Fir sorted chunks ko MERGE SORT ki tarah MERGE karo

# Python me hume khud implement karne ki ZAROORAT NAHI hai -
# built-in sorted()/list.sort() already Tim Sort use karte hain!

arr = [5, 3, 8, 1, 9, 2]
print(sorted(arr))     # Output: [1, 2, 3, 5, 8, 9]  (naya sorted list, original same)
arr.sort()              # In-place sort (original array khud change hota hai)
print(arr)              # Output: [1, 2, 3, 5, 8, 9]

# Custom key aur reverse bhi de sakte hain
students = [("Ankit", 85), ("Rahul", 92), ("Aman", 78)]
print(sorted(students, key=lambda x: x[1]))          # Output: [('Aman', 78), ('Ankit', 85), ('Rahul', 92)]
print(sorted(students, key=lambda x: x[1], reverse=True))  # Descending order

# FAYDA: STABLE, real-world data (jisme aksar chhote sorted chunks
# already hote hain) pe bahut FAST hota hai - best case O(n)
# USE CASE: Python/Java ke andar HAMESHA use hota hai - practically
# ye SABSE zyada use hone wala sorting algorithm hai (kyunki built-in hai)


# ============================================================
# 11. COUNTING SORT (Non-Comparison Based - Bahut FAST for known range)
# ============================================================

# LOGIC: Comparison KARTE HI NAHI! Har element ki FREQUENCY count karo
# ek separate array me, fir usi se sorted output बना do.
# SIRF tab kaam karta hai jab elements ek CHHOTE, KNOWN RANGE (0 to k) me hon.

def counting_sort(arr):
    if not arr:
        return arr
    max_val = max(arr)
    count = [0] * (max_val + 1)

    for num in arr:
        count[num] += 1

    result = []
    for num, freq in enumerate(count):
        result.extend([num] * freq)

    return result

print(counting_sort([4, 2, 2, 8, 3, 3, 1]))   # Output: [1, 2, 2, 3, 3, 4, 8]

# FAYDA: O(n + k) - Comparison-based sorts ki O(n log n) LIMIT ko TOD deta hai!
# NUKSAAN: Agar range (k) bahut bada ho (jaise 1 se 10 crore), to O(k) space
# BAHUT zyada lag jayegi - PRACTICAL nahi rehta

# USE CASE: Marks/Ages sort karna (chhota fixed range), Radix Sort ka
# ek HELPER step ke roop me (aage dekhenge)


# ============================================================
# 12. RADIX SORT (Non-Comparison Based - Digit by Digit)
# ============================================================

# LOGIC: Numbers ko UNIT digit se sort karo (Counting Sort use karke),
# fir TENS digit se, fir HUNDREDS digit se... jab tak sabse bada
# digit khatam na ho jaye. Har step STABLE sort hona chahiye.

def counting_sort_for_radix(arr, exp):
    n = len(arr)
    output = [0] * n
    count = [0] * 10   # digits 0-9

    for num in arr:
        index = (num // exp) % 10
        count[index] += 1

    for i in range(1, 10):
        count[i] += count[i - 1]

    for i in range(n - 1, -1, -1):
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1

    for i in range(n):
        arr[i] = output[i]

def radix_sort(arr):
    if not arr:
        return arr
    max_val = max(arr)
    exp = 1
    while max_val // exp > 0:
        counting_sort_for_radix(arr, exp)
        exp *= 10
    return arr

print(radix_sort([170, 45, 75, 90, 802, 24, 2, 66]))
# Output: [2, 24, 45, 66, 75, 90, 170, 802]

# FAYDA: O(d * (n+k)) - agar digits (d) fix hain (jaise phone numbers,
# fixed-length IDs), to ye LINEAR time me sort kar deta hai!
# NUKSAAN: Sirf INTEGERS/fixed-format data pe kaam karta hai, general
# comparison (strings, floats, custom objects) ke liye directly nahi

# USE CASE: Large integer datasets, phone numbers sort karna, fixed-width strings


# ============================================================
# 13. BUCKET SORT (Non-Comparison Based - UNIFORMLY distributed data)
# ============================================================

# LOGIC: Elements ko multiple "BUCKETS" me distribute karo (range ke
# hisaab se), har bucket ko ALAG SE sort karo (Insertion Sort se),
# fir sabhi buckets ko order me JOD do.

def bucket_sort(arr):
    if not arr:
        return arr

    num_buckets = len(arr)
    max_val = max(arr)
    min_val = min(arr)
    range_val = (max_val - min_val) / num_buckets + 1

    buckets = [[] for _ in range(num_buckets)]

    for num in arr:
        index = int((num - min_val) / range_val)
        buckets[index].append(num)

    result = []
    for bucket in buckets:
        result.extend(sorted(bucket))   # har bucket ko chhota sort (Insertion Sort ki tarah)

    return result

print(bucket_sort([0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51]))
# Output: [0.23, 0.25, 0.32, 0.42, 0.47, 0.51, 0.52]

# FAYDA: Average case O(n+k) - agar data UNIFORMLY DISTRIBUTED hai
# (jaise 0 se 1 ke beech random floats), to ye BAHUT fast hai
# NUKSAAN: Agar saare elements EK HI bucket me chale jaayein
# (non-uniform data), to worst case O(n²) ho jata hai

# USE CASE: Floating point numbers jo uniformly distributed hon,
# external sorting (data chunks me disk se load karke sort karna)


# ============================================================
# 14. Hybrid/Specialized (Brief Overview - Kam Common, Concept Samajhna Kaafi Hai)
# ============================================================

# INTRO SORT (Introspective Sort):
# - Quick Sort se SHURU karta hai, agar recursion depth bahut zyada
#   ho jaye (worst case O(n²) ka signal), to Heap Sort me SWITCH kar leta hai
# - C++ ka std::sort() ISI algorithm ko use karta hai!

# TREE SORT:
# - Elements se ek Binary Search Tree banao, fir IN-ORDER traversal
#   karo - automatically sorted order milta hai
# - Time: O(n log n) average, O(n²) worst (agar tree unbalanced ho jaye)

def tree_sort(arr):
    class TreeNode:
        def __init__(self, val):
            self.val = val
            self.left = None
            self.right = None

    def insert(root, val):
        if root is None:
            return TreeNode(val)
        if val < root.val:
            root.left = insert(root.left, val)
        else:
            root.right = insert(root.right, val)
        return root

    def inorder(root, result):
        if root:
            inorder(root.left, result)
            result.append(root.val)
            inorder(root.right, result)

    root = None
    for num in arr:
        root = insert(root, num)
    result = []
    inorder(root, result)
    return result

print(tree_sort([5, 3, 8, 1, 4]))   # Output: [1, 3, 4, 5, 8]


# CYCLE SORT:
# - Jab hum MINIMUM NUMBER OF WRITES/SWAPS chahte hain (memory writes
#   expensive hon jaise EEPROM/Flash), tab use hota hai
# - Har element ko DIRECTLY apni FINAL sorted position pe place karta hai

def cycle_sort(arr):
    n = len(arr)
    for cycle_start in range(n - 1):
        item = arr[cycle_start]
        pos = cycle_start
        for i in range(cycle_start + 1, n):
            if arr[i] < item:
                pos += 1
        if pos == cycle_start:
            continue
        while item == arr[pos]:
            pos += 1
        arr[pos], item = item, arr[pos]
        while pos != cycle_start:
            pos = cycle_start
            for i in range(cycle_start + 1, n):
                if arr[i] < item:
                    pos += 1
            while item == arr[pos]:
                pos += 1
            arr[pos], item = item, arr[pos]
    return arr

print(cycle_sort([20, 40, 50, 10, 30]))   # Output: [10, 20, 30, 40, 50]

# BITONIC SORT:
# - Parallel computing ke liye design kiya gaya (GPU/hardware sorting)
# - Sequential CPU pe O(n log²n) hai (comparison sorts se slower),
#   lekin PARALLEL hardware pe bahut fast hai kyunki comparisons
#   independent hote hain


# ============================================================
# PART: Konsa Sorting Algorithm KAB USE KAREIN (Decision Guide)
# ============================================================

# Situation                                  -> Best Choice
# --------------------------------------------------------------
# General purpose (default)                   -> Tim Sort (Python built-in sort())
# Guaranteed O(n log n), O(1) space needed     -> Heap Sort
# Stability zaroori hai                        -> Merge Sort ya Tim Sort
# Average case FASTEST chahiye, memory ok       -> Quick Sort (random pivot ke sath)
# Chhota array (n < 20)                         -> Insertion Sort
# Data KNOWN SMALL RANGE me hai (jaise 0-100)   -> Counting Sort
# Fixed-digit integers (phone numbers, IDs)      -> Radix Sort
# Uniformly distributed floats                   -> Bucket Sort
# Minimum writes/swaps chahiye (flash memory)     -> Cycle Sort ya Selection Sort
# Linked List sort karna hai                       -> Merge Sort


# ============================================================
# Important Interview Questions Related to Sorting
# ============================================================

# Q1: Sort an array of 0s, 1s, and 2s (Dutch National Flag Algorithm)
def sort_012(arr):
    low, mid, high = 0, 0, len(arr) - 1
    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
    return arr

print(sort_012([0, 1, 2, 0, 1, 2, 1, 0]))   # Output: [0, 0, 0, 1, 1, 1, 2, 2]
# Time: O(n), Space: O(1) - SINGLE PASS me sort ho gaya (counting sort se bhi fast)


# Q2: Find Kth Smallest/Largest Element (bina PURA sort kiye)
import heapq

def kth_smallest(arr, k):
    return heapq.nsmallest(k, arr)[-1]

print(kth_smallest([7, 10, 4, 3, 20, 15], 3))   # Output: 7
# NOTE: Poore array ko O(n log n) sort karne ki zaroorat NAHI -
# heap se O(n log k) me nikal sakte hain


# Q3: Check if array can be sorted using ONLY ADJACENT swaps
# (Ye basically Bubble Sort ka concept hi hai - HAMESHA True hota hai
# comparison-based array ke liye, isliye ye trick question hai)


# Q4: Merge Overlapping Intervals (Sorting ka practical application)
def merge_intervals(intervals):
    intervals.sort(key=lambda x: x[0])   # start time ke basis pe sort
    merged = [intervals[0]]

    for current in intervals[1:]:
        last = merged[-1]
        if current[0] <= last[1]:
            last[1] = max(last[1], current[1])
        else:
            merged.append(current)

    return merged

print(merge_intervals([[1,3],[2,6],[8,10],[15,18]]))
# Output: [[1, 6], [8, 10], [15, 18]]


# ============================================================
# IMPORTANT POINTS - Mistakes/Gotchas to Remember
# ============================================================

# POINT 1: "STABLE" sort ka matlab hai equal elements ka RELATIVE ORDER
#          maintain rehta hai. Merge Sort, Insertion Sort, Bubble Sort,
#          Tim Sort STABLE hain. Quick Sort aur Heap Sort STABLE NAHI hain.

# POINT 2: Quick Sort ka WORST CASE O(n²) hota hai jab PIVOT selection
#          galat ho (already sorted array + last element pivot) -
#          RANDOM PIVOT ya MEDIAN-OF-THREE se ye avoid hota hai

# POINT 3: Counting/Radix/Bucket Sort "COMPARISON-BASED" NAHI hain,
#          isliye ye O(n log n) ki THEORETICAL LOWER BOUND ko BYPASS
#          kar sakte hain - lekin sirf SPECIFIC data types/ranges pe

# POINT 4: Python ka built-in sorted()/list.sort() Tim Sort use karta
#          hai - practically ye 99% cases me BEST CHOICE hai, khud se
#          sorting algorithm implement karne ki zaroorat NAHI (interviews
#          ke alawa)

# POINT 5: In-place sort ka matlab O(1) extra space (Bubble, Selection,
#          Insertion, Quick*, Heap). Merge Sort, Counting Sort IN-PLACE NAHI hain.

# POINT 6: "n log n" comparison-based sorting ki THEORETICAL LIMIT hai -
#          isse BEHTAR comparison-based algorithm NAHI ban sakta
#          (decision tree proof se saabit hota hai)


# ============================================================
# Quick Revision
# ============================================================

# Bubble/Selection/Insertion Sort
#     -> Simple, O(n²), sirf chhote data/seekhne ke liye
#
# Merge Sort
#     -> Divide & Conquer, O(n log n) GUARANTEED, STABLE, O(n) space
#
# Quick Sort
#     -> Divide & Conquer, O(n log n) average, FASTEST practically, O(1) space
#
# Heap Sort
#     -> O(n log n) guaranteed + O(1) space (best of both, but not stable)
#
# Counting/Radix/Bucket Sort
#     -> Non-comparison based, O(n) possible, but SPECIFIC use cases
#
# Tim Sort
#     -> Python/Java ka default, Merge+Insertion hybrid, real-world FASTEST


# ============================================================
# Easy Memory Trick
# ============================================================

# Bubble Sort      -> "SWAP NEIGHBORS REPEATEDLY"
# Selection Sort   -> "FIND MIN, PLACE FRONT"
# Insertion Sort   -> "CARDS IN HAND"
# Merge Sort       -> "DIVIDE, SORT, MERGE"
# Quick Sort       -> "PICK PIVOT, PARTITION"
# Heap Sort        -> "BUILD HEAP, EXTRACT MAX"
# Counting Sort    -> "COUNT FREQUENCIES"
# Radix Sort       -> "DIGIT BY DIGIT"
# Bucket Sort      -> "DISTRIBUTE INTO BUCKETS"
# Tim Sort         -> "PYTHON'S DEFAULT (HYBRID)"