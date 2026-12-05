# DSA: Hashing (Deep Dive) - Concepts, Implementation, Collision Handling, Interview Questions

# Hashing ek TECHNIQUE hai jisme hum kisi DATA (key) ko ek
# "HASH FUNCTION" se guzaar kar ek INDEX/ADDRESS nikalte hain,
# taaki wo data O(1) AVERAGE time me STORE/SEARCH ho sake.
#
# Python me "dict" aur "set" INTERNALLY Hash Table hi hain -
# jo already humne padha hai, lekin ab HASHING ke UNDERLYING
# CONCEPTS aur DSA PATTERNS deeply samjhenge.


# ============================================================
# PART 1: Hashing Kya Hai? (Concept)
# ============================================================

# NORMAL Array me search karna: O(n) (Linear Search) ya O(log n)
# (Binary Search - agar sorted ho)
# HASHING me search karna: O(1) AVERAGE case - kyunki HASH FUNCTION
# seedha BATA deta hai element KAHA hai (index nikal deta hai)

# HASH FUNCTION: Ek function jo KISI BHI input (key) ko ek FIXED
# SIZE NUMBER (hash value/hash code) me convert karta hai
#
#   "Ankit"  --hash function-->  index 3
#   "Rahul"  --hash function-->  index 7
#   "Aman"   --hash function-->  index 1

# Python me built-in hash() function hai jo ye kaam karta hai
print(hash("Ankit"))    # Output: kuch bada number (har run me DIFFERENT ho sakta hai strings ke liye)
print(hash(42))          # Output: 42 (integers apna hash khud hote hain)
print(hash(3.14))        # Output: kuch number

# NOTE: hash() SIRF IMMUTABLE objects pe kaam karta hai
# print(hash([1,2,3]))   # Ye ERROR dega: TypeError: unhashable type: 'list'
# Kyunki List MUTABLE hai - agar hash le lein aur baad me list change ho
# jaye, to hash INVALID ho jayega. Isliye dict keys/set elements
# HAMESHA immutable (string, number, tuple) hone chahiye.


# ============================================================
# PART 2: Hash Table Kaise Kaam Karta Hai (Internal Working)
# ============================================================

#   Key           Hash Function        Index/Bucket
#   "Ankit"  ---->   hash() % size --->    3
#   "Rahul"  ---->   hash() % size --->    7
#
#   Array (Buckets):
#   [0]: empty
#   [1]: empty
#   [2]: empty
#   [3]: ("Ankit", data)
#   [4]: empty
#   ...
#   [7]: ("Rahul", data)

# STEPS:
# 1. Key ko HASH FUNCTION se guzaro -> ek bada number milta hai
# 2. Us number ka "% table_size" lo -> ek VALID INDEX milta hai
# 3. Us index (bucket) pe key-value pair STORE kar do


# ============================================================
# PART 3: Hash Table - Manual/From-Scratch Implementation
# ============================================================

class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]   # Har bucket ek LIST hai (chaining ke liye)

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self._hash(key)
        # Agar key ALREADY EXIST karti hai, to update kar do
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)
                return
        self.table[index].append((key, value))

    def get(self, key):
        index = self._hash(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        raise KeyError(f"Key '{key}' not found")

    def delete(self, key):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                del self.table[index][i]
                return
        raise KeyError(f"Key '{key}' not found")

    def display(self):
        for i, bucket in enumerate(self.table):
            if bucket:
                print(f"Index {i}: {bucket}")


ht = HashTable(size=5)
ht.insert("Ankit", 90)
ht.insert("Rahul", 85)
ht.insert("Aman", 78)
ht.display()
# Output (indexes hash function pe depend karte hain):
# Index 0: [('Ankit', 90)]
# Index 2: [('Aman', 78)]
# Index 3: [('Rahul', 85)]

print(ht.get("Ankit"))   # Output: 90
ht.delete("Ankit")
# print(ht.get("Ankit"))  # Ab ye KeyError dega


# ============================================================
# PART 4: COLLISION - Jab Do Keys ka SAME Index aa jaye
# ============================================================

# COLLISION tab hoti hai jab 2 DIFFERENT keys ka HASH same
# INDEX pe map ho jaye. Ye HONA NORMAL hai (Pigeonhole Principle -
# agar keys zyada hain aur buckets kam, to collisions honi hi hain).
# Collision HANDLE karne ke 2 MAIN tarike hain:


# ---- METHOD 1: CHAINING (Separate Chaining) ----
# Har bucket ek LIST/LINKED LIST hoti hai. Collision hone pe,
# naya element USI bucket ki LIST me APPEND ho jata hai (jaise
# humne upar HashTable class me kiya - ye CHAINING hi hai)

#   Index 3: [("Ankit", 90), ("Vivek", 88)]   <- dono ka hash 3 aaya, dono list me hain

# FAYDA: Implement karna EASY hai, table kabhi "FULL" nahi hota
# NUKSAAN: Agar EK bucket me BAHUT saari keys chali jaayein
#          (bad hash function), to us bucket ki search O(n) ho jaati hai


# ---- METHOD 2: OPEN ADDRESSING (Linear Probing) ----
# Agar collision ho, to AGLE available slot me daal do (index+1,
# index+2, ...) jab tak khali jagah na mil jaye

class HashTableOpenAddressing:
    def __init__(self, size=10):
        self.size = size
        self.table = [None] * size

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self._hash(key)
        original_index = index
        while self.table[index] is not None and self.table[index][0] != key:
            index = (index + 1) % self.size   # LINEAR PROBING - agla slot check karo
            if index == original_index:
                raise Exception("Hash Table is FULL")
        self.table[index] = (key, value)

    def get(self, key):
        index = self._hash(key)
        original_index = index
        while self.table[index] is not None:
            if self.table[index][0] == key:
                return self.table[index][1]
            index = (index + 1) % self.size
            if index == original_index:
                break
        raise KeyError(f"Key '{key}' not found")

hto = HashTableOpenAddressing(size=5)
hto.insert("A", 1)
hto.insert("F", 2)   # Maan lo "A" aur "F" ka hash SAME index pe collide karta hai
print(hto.table)
print(hto.get("F"))

# OTHER Open Addressing techniques:
# - Quadratic Probing: index + 1², index + 2², index + 3²... (clustering kam hoti hai)
# - Double Hashing: DOOSRA hash function use karke step size decide karna

# FAYDA: Memory-efficient (extra list nahi banti), CACHE-friendly hai
# NUKSAAN: Table "FULL" ho sakta hai, DELETE karna complex hota hai
#          (tombstone marker use karna padta hai)


# ============================================================
# PART 5: Load Factor aur Resizing
# ============================================================

# LOAD FACTOR = (number of elements) / (table size)
# Jab Load Factor ek THRESHOLD (usually 0.7) se ZYADA ho jaye,
# to Hash Table ka SIZE badha diya jata hai (usually DOUBLE), aur
# SAARE elements REHASH kiye jaate hain naye size ke sath.
#
# Python ka dict INTERNALLY yahi karta hai - jab dict bhar jata hai,
# to automatically bada table bana ke sab REHASH kar deta hai.
# Isi wajah se dict.insert() AVERAGE O(1) hota hai (kabhi kabhi
# resize hone pe O(n) lagta hai, lekin AMORTIZED O(1) rehta hai)


# ============================================================
# PART 6: Python's dict/set - Real-World Usage (RECOMMENDED)
# ============================================================

# Real projects/interviews me KHUD Hash Table implement karne ki
# zaroorat NAHI - Python ka dict/set already HIGHLY OPTIMIZED
# Hash Table hai (C me likha gaya hai internally)

# dict - Key-Value pairs
student_marks = {"Ankit": 90, "Rahul": 85}
student_marks["Aman"] = 78          # Insert - O(1) average
print(student_marks["Ankit"])       # Access - O(1) average
print("Ankit" in student_marks)     # Search - O(1) average - Output: True
del student_marks["Ankit"]           # Delete - O(1) average

# set - Sirf UNIQUE keys (no values)
unique_ids = {101, 102, 103}
unique_ids.add(104)
print(102 in unique_ids)   # Output: True - O(1) average

# defaultdict aur Counter (collections module - already padha hai)
from collections import defaultdict, Counter
graph = defaultdict(list)
freq = Counter([1, 1, 2, 3, 3, 3])


# ============================================================
# PART 7: Time Complexity Table
# ============================================================

# Operation      Average Case    Worst Case (bad hash function/many collisions)
# ------------------------------------------------------------------------------
# Insert            O(1)                    O(n)
# Search             O(1)                    O(n)
# Delete              O(1)                    O(n)
# Space               O(n)                    O(n)

# NOTE: Worst case TABHI hota hai jab HASH FUNCTION bahut BAD ho
# (saari keys SAME bucket me collide karein) - GOOD hash function
# se practically ALWAYS O(1) milta hai


# ============================================================
# PART 8: Use Cases (Kab Hashing Use Karein)
# ============================================================

# - FAST lookup/search chahiye ho (O(1) average)
# - DUPLICATE elements check/remove karna ho
# - FREQUENCY counting (kitni baar koi element aaya)
# - CACHING (jaise memoization - functools file me lru_cache isi pe based hai)
# - Database INDEXING
# - Two Sum jaisi problems (complement dhundhna FAST)
# - GROUPING data (anagrams group karna, category-wise grouping)
# - Set operations (union, intersection, difference FAST karna)


# ============================================================
# PART 9: Important Interview Questions (with code)
# ============================================================

# Q1: Two Sum (SABSE COMMON HASHING QUESTION - Brute Force vs Optimized)

# ---- BRUTE FORCE: O(n²) - har pair check karo ----
def two_sum_brute(arr, target):
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] + arr[j] == target:
                return [i, j]
    return []

print(two_sum_brute([2, 7, 11, 15], 9))   # Output: [0, 1]

# ---- OPTIMIZED: O(n) - Hashing se COMPLEMENT dhundo ----
def two_sum_optimized(arr, target):
    seen = {}   # value -> index
    for i, num in enumerate(arr):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

print(two_sum_optimized([2, 7, 11, 15], 9))   # Output: [0, 1]
# IDEA: Har element ke liye "target - current" DHUNDO hash table me -
# agar wo PEHLE se dekha hua hai, to ANSWER mil gaya - EK HI PASS me!


# Q2: Check for Duplicates in Array
def contains_duplicate(arr):
    seen = set()
    for num in arr:
        if num in seen:
            return True
        seen.add(num)
    return False

print(contains_duplicate([1, 2, 3, 1]))   # Output: True
print(contains_duplicate([1, 2, 3, 4]))   # Output: False


# Q3: First Non-Repeating Character in a String
def first_non_repeating_char(s):
    freq = Counter(s)
    for char in s:
        if freq[char] == 1:
            return char
    return None

print(first_non_repeating_char("swiss"))   # Output: w


# Q4: Group Anagrams
def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        key = "".join(sorted(word))   # Sorted letters = SAME for anagrams
        groups[key].append(word)
    return list(groups.values())

print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
# Output: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]


# Q5: Subarray Sum Equals K (Prefix Sum + Hashing - IMPORTANT PATTERN)
def subarray_sum_equals_k(arr, k):
    count = 0
    prefix_sum = 0
    sum_freq = {0: 1}   # sum=0 already EK BAAR dekha hua hai (empty subarray)

    for num in arr:
        prefix_sum += num
        # Agar (prefix_sum - k) PEHLE dekha hai, matlab beech ka subarray sum = k
        if (prefix_sum - k) in sum_freq:
            count += sum_freq[prefix_sum - k]
        sum_freq[prefix_sum] = sum_freq.get(prefix_sum, 0) + 1

    return count

print(subarray_sum_equals_k([1, 1, 1], 2))   # Output: 2
print(subarray_sum_equals_k([1, 2, 3], 3))   # Output: 2


# Q6: Longest Consecutive Sequence (O(n) using Set)
def longest_consecutive(arr):
    num_set = set(arr)
    longest = 0

    for num in num_set:
        if num - 1 not in num_set:   # Sirf SEQUENCE ke START se shuru karo
            current = num
            length = 1
            while current + 1 in num_set:
                current += 1
                length += 1
            longest = max(longest, length)

    return longest

print(longest_consecutive([100, 4, 200, 1, 3, 2]))   # Output: 4 (1,2,3,4)


# Q7: Two Arrays - Check if one is a PERMUTATION/Anagram of another
def is_anagram(s1, s2):
    return Counter(s1) == Counter(s2)

print(is_anagram("listen", "silent"))   # Output: True


# Q8: Find All Pairs with Given Sum (return ALL pairs, not just one)
def find_all_pairs_with_sum(arr, target):
    seen = set()
    pairs = []
    for num in arr:
        complement = target - num
        if complement in seen:
            pairs.append((complement, num))
        seen.add(num)
    return pairs

print(find_all_pairs_with_sum([1, 5, 7, -1, 5], 6))
# Output: [(1, 5), (7, -1), (1, 5)]


# Q9: LRU Cache Design (Hashing + Doubly Linked List - ADVANCED)
# Python me OrderedDict se EASILY implement ho jata hai

from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.capacity = capacity

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)   # Recently used -> end me le jao
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)   # SABSE PURANA (least recently used) hatao

lru = LRUCache(2)
lru.put(1, "A")
lru.put(2, "B")
print(lru.get(1))   # Output: A (aur 1 ab "recently used" ban gaya)
lru.put(3, "C")      # Cache full hai, 2 (least recently used) HATEGA
print(lru.get(2))   # Output: -1 (already evict ho gaya)


# Q10: Isomorphic Strings (Two-way mapping check using Hashing)
def is_isomorphic(s, t):
    if len(s) != len(t):
        return False
    map_s_to_t = {}
    map_t_to_s = {}

    for c1, c2 in zip(s, t):
        if c1 in map_s_to_t and map_s_to_t[c1] != c2:
            return False
        if c2 in map_t_to_s and map_t_to_s[c2] != c1:
            return False
        map_s_to_t[c1] = c2
        map_t_to_s[c2] = c1

    return True

print(is_isomorphic("egg", "add"))    # Output: True
print(is_isomorphic("foo", "bar"))    # Output: False


# ============================================================
# PART 10: IMPORTANT POINTS - Mistakes/Gotchas to Remember
# ============================================================

# POINT 1: Dictionary/Set keys HAMESHA IMMUTABLE hone chahiye
#          (string, int, float, tuple) - List/Dict/Set khud KEY
#          nahi ban sakte (unhashable type error)

# POINT 2: Hash Table me WORST CASE O(n) ho sakta hai agar hash
#          function BAD ho (saari keys same bucket me collide karein) -
#          isliye GOOD hash function design karna important hota hai

# POINT 3: "Two Sum" jaisi problems me HAMESHA sochna chahiye:
#          "Kya main ek EXTRA pass/space use karke O(n²) se O(n) pe
#          aa sakta hoon?" - Hashing se ye BAHUT baar POSSIBLE hota hai

# POINT 4: Prefix Sum + Hashing ek BAHUT POWERFUL combo hai (Subarray
#          Sum Equals K jaisi problems) - "sum_freq[0] = 1" initialize
#          karna MAT bhoolna (empty subarray case handle karta hai)

# POINT 5: Set operations (union |, intersection &, difference -)
#          bahut FAST hain (O(min(len(a), len(b))) approx) - array
#          intersection jaisi problems me SET use karna comparison
#          se BEHTAR hota hai

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a & b)   # Output: {3, 4} (intersection)
print(a | b)   # Output: {1, 2, 3, 4, 5, 6} (union)
print(a - b)   # Output: {1, 2} (difference)

# POINT 6: dict.get(key, default) use karo dict[key] ki jagah jab
#          key EXIST na karne ka chance ho - warna KeyError aayega


# ============================================================
# Quick Revision
# ============================================================

# Hashing
#     -> Key ko Hash Function se INDEX me convert karna, O(1) average access
#
# Collision
#     -> Do keys ka SAME index - Chaining (list/LL) ya Open Addressing (probing) se solve
#
# Load Factor
#     -> elements/table_size - THRESHOLD cross hone pe RESIZE hota hai
#
# Python dict/set
#     -> Already optimized Hash Table - khud implement karne ki zaroorat nahi
#
# Common Patterns
#     -> Two Sum (complement), Frequency Counting, Group Anagrams,
#        Prefix Sum + Hashing, LRU Cache (OrderedDict)


# ============================================================
# Easy Memory Trick
# ============================================================

# Hashing          -> "KEY TO INDEX, O(1) AVERAGE"
# Collision        -> "TWO KEYS, SAME BUCKET"
# Chaining         -> "LIST IN EACH BUCKET"
# Open Addressing  -> "FIND NEXT EMPTY SLOT"
# Two Sum Pattern  -> "STORE SEEN, CHECK COMPLEMENT"
# Prefix Sum + Hash -> "STORE RUNNING SUM FREQUENCY"
