# Python random Module

# random is a built-in Python module.
# It generates pseudo-random numbers and lets you pick, shuffle
# aur sample elements randomly.
# Mainly used in games, simulations, testing aur randomized algorithms (DSA / interview).
#
# Note: random module "pseudo-random" hai (Mersenne Twister algorithm).
# Passwords / tokens / security ke liye "secrets" module use karo, random nahi.
# Note: numpy ka random alag hota hai (numpy.random), yeh standard library wala hai.


# Important Functions in random Module
'''
  1. random()        -> 0.0 se 1.0 ke beech float (1.0 shamil nahi)
  2. uniform(a, b)   -> a se b ke beech float
  3. randint(a, b)   -> a se b ke beech integer (dono shamil)
  4. randrange(...)  -> range() ki tarah random integer (stop shamil nahi)
  5. choice(seq)     -> Sequence me se 1 random element
  6. choices(seq, k) -> k elements (replacement ke saath, repeat ho sakte hain)
  7. sample(seq, k)  -> k unique elements (replacement ke bina)
  8. shuffle(list)   -> List ko usi jagah (in-place) shuffle karta hai
  9. seed(x)         -> Same random sequence dobara paane ke liye
 10. getrandbits(k)  -> k bits ka random integer
'''


# ============================================================
# 1. random() - Random Float [0.0, 1.0)
# ============================================================

# 0.0 shamil hai, 1.0 shamil nahi.
# Baaki saare random functions isi pe based hote hain.

import random

print(random.random())      # Output: random (e.g. 0.7364712141640124)
print(random.random())      # Output: random (e.g. 0.20609823213950174)

# Probability simulate karna (30% chance)
if random.random() < 0.3:
    print("Event hua")      # 30% chance me chalega
else:
    print("Event nahi hua") # 70% chance me chalega


# ============================================================
# 2. uniform(a, b) - Random Float in Range
# ============================================================

# a aur b ke beech random float deta hai.
# Rounding ki wajah se b kabhi kabhi shamil ho sakta hai.

import random

print(random.uniform(1, 10))     # Output: random (e.g. 5.372186104531)
print(random.uniform(-1, 1))     # Output: random (e.g. -0.4521098)


# ============================================================
# 3. randint(a, b) - Random Integer (a aur b DONO shamil)
# ============================================================

# Dice roll, OTP, random index, etc.

import random

print(random.randint(1, 6))      # Output: random 1 se 6 (dono shamil)
print(random.randint(10, 20))    # Output: random 10 se 20

# 4 digit OTP
otp = random.randint(1000, 9999)
print(otp)                       # Output: random (e.g. 5821)

# Dhyan do: randint(a, b) me a <= b hona chahiye
# random.randint(5, 1)           # ValueError: empty range in randrange(5, 2)


# ============================================================
# 4. randrange(start, stop, step) - range() jaisa
# ============================================================

# stop shamil NAHI hota (bilkul range() ki tarah).
# step bhi de sakte ho.

import random

print(random.randrange(10))          # Output: random 0 se 9
print(random.randrange(5, 10))       # Output: random 5 se 9
print(random.randrange(0, 100, 10))  # Output: random from 0, 10, 20, ... 90 (step 10)
print(random.randrange(1, 10, 2))    # Output: random odd number 1, 3, 5, 7, 9

# Random index nikalna
arr = [10, 20, 30, 40]
idx = random.randrange(len(arr))     # 0 se 3
print(arr[idx])                      # Output: random element


# ============================================================
# 5. choice(seq) - Ek Random Element
# ============================================================

# List, tuple, string me se 1 random element deta hai.
# Set ya dict pe seedha nahi chalta (sequence chahiye).

import random

names = ["Ankit", "Rahul", "Aman"]
print(random.choice(names))          # Output: random (e.g. Rahul)
print(random.choice("PYTHON"))       # Output: random character (e.g. T)
print(random.choice((1, 2, 3)))      # Output: random (tuple bhi chalta hai)

# random.choice([])                  # IndexError: Cannot choose from an empty sequence


# ============================================================
# 6. choices(seq, weights, k) - Replacement ke saath (repeat ho sakta hai)
# ============================================================

# k elements deta hai, same element dobara aa sakta hai.
# weights se probability control kar sakte ho.
# Hamesha LIST return karta hai.

import random

colors = ["red", "green", "blue"]
print(random.choices(colors, k=5))
# Output: random list (e.g. ['red', 'red', 'blue', 'green', 'red'])  <- repeat ho gaya

# Weighted choice: A ka chance 70%, B ka 30%
print(random.choices(["A", "B"], weights=[70, 30], k=10))
# Output: random list (e.g. ['A', 'A', 'B', 'A', 'A', 'A', 'B', 'A', 'A', 'A'])

# Sirf 1 chahiye weights ke saath
result = random.choices(["win", "lose"], weights=[1, 9])[0]
print(result)                        # Output: random ('lose' zyada aayega)

# cum_weights bhi de sakte ho (cumulative weights)
print(random.choices(["A", "B", "C"], cum_weights=[10, 40, 100], k=3))
# Output: random list (A=10%, B=30%, C=60% chance)


# ============================================================
# 7. sample(population, k) - Replacement ke BINA (unique)
# ============================================================

# k alag alag (unique positions wale) elements deta hai.
# Lottery, random team selection, random subset.
# Original list change nahi hoti.

import random

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(random.sample(nums, 3))        # Output: random (e.g. [7, 2, 9])  <- repeat nahi hoga
print(random.sample(range(1, 50), 6))# Output: random 6 unique numbers (lottery)

# Shuffled COPY chahiye (original safe rakhni ho)
original = [1, 2, 3, 4]
shuffled = random.sample(original, len(original))
print(shuffled)                      # Output: random order (e.g. [3, 1, 4, 2])
print(original)                      # Output: [1, 2, 3, 4]  (change nahi hui)

# counts parameter (Python 3.9+): elements ki multiple copies maan ke sample
print(random.sample(["red", "blue"], counts=[4, 2], k=3))
# Output: random (red 4 baar, blue 2 baar maana gaya)

# Errors
# random.sample([1, 2], 5)           # ValueError: Sample larger than population or is negative
# random.sample({1, 2, 3}, 2)        # TypeError (Python 3.11+): set nahi chalega, list(s) karo


# ============================================================
# 8. shuffle(list) - In-place Shuffle
# ============================================================

# List ko usi jagah mix kar deta hai.
# RETURN KUCH NAHI KARTA (None).
# Sirf mutable list pe chalta hai (tuple / string pe nahi).

import random

cards = [1, 2, 3, 4, 5]
random.shuffle(cards)
print(cards)                         # Output: random order (e.g. [3, 5, 1, 4, 2])

# Common galti
x = random.shuffle(cards)
print(x)                             # Output: None   (shuffle kuch return nahi karta)

# Tuple / string shuffle karna ho to list banao
word = "python"
chars = list(word)
random.shuffle(chars)
print("".join(chars))                # Output: random (e.g. 'ntophy')

# random.shuffle((1, 2, 3))          # TypeError: 'tuple' object does not support item assignment


# ============================================================
# 9. seed(x) - Reproducible Random Numbers
# ============================================================

# Same seed -> Same sequence of random numbers.
# Debugging, testing aur result reproduce karne ke liye zaruri.
# Seed na do to system time / OS se automatically seed hota hai.

import random

random.seed(42)
print(random.random())               # Output: 0.6394267984578837  (har baar yahi)

random.seed(42)
print(random.random())               # Output: 0.6394267984578837  (same!)

random.seed(42)
print(random.randint(1, 100))        # Output: 82   (Python 3.x me same)

# Note: exact values Python version ke hisaab se alag ho sakti hain,
# lekin ek hi version me same seed hamesha same result deta hai.

# getstate() / setstate() - state save karke wapas laana
state = random.getstate()
a = random.random()
random.setstate(state)
b = random.random()
print(a == b)                        # Output: True


# ============================================================
# 10. Random Class - Alag Generator Instance
# ============================================================

# random.Random(seed) ek independent generator deta hai.
# Global random state se alag rehta hai (multiple generators ke liye useful).

import random

rng1 = random.Random(5)
rng2 = random.Random(5)
print(rng1.randint(1, 100) == rng2.randint(1, 100))   # Output: True (same seed)

random.seed(0)                       # global seed alag hai, rng1/rng2 pe asar nahi


# ============================================================
# 11. getrandbits(k) aur randbytes(n)
# ============================================================

# getrandbits(k) -> k bits ka random integer (0 se 2**k - 1)
# randbytes(n)   -> n random bytes (Python 3.9+)

import random

print(random.getrandbits(8))         # Output: random 0 se 255
print(random.getrandbits(1))         # Output: random 0 ya 1 (coin flip)
print(random.randbytes(4))           # Output: random (e.g. b'\x8f\x1c\xa2\x07')


# ============================================================
# 12. Distributions (Statistics / Simulation)
# ============================================================

# gauss(mu, sigma)        -> Normal (bell curve) distribution
# normalvariate(mu, sigma)-> Normal distribution (thoda slow, thread-safe)
# triangular(low, high, mode) -> Triangular distribution
# expovariate(lambd)      -> Exponential distribution
# betavariate, gammavariate, lognormvariate... bhi hain

import random

print(random.gauss(0, 1))            # Output: random (e.g. -0.3217), mean 0 ke aaspaas
print(random.gauss(170, 10))         # Output: random (e.g. 174.2), height jaisa data
print(random.triangular(1, 10, 3))   # Output: random 1 se 10, 3 ke aaspaas zyada
print(random.expovariate(0.5))       # Output: random (e.g. 1.23), waiting time jaisa


# ============================================================
# 13. secrets Module (Security ke liye)
# ============================================================

# random predictable ho sakta hai (seed pata ho to).
# Password, OTP, token, API key ke liye secrets use karo.
# random.SystemRandom() bhi OS ke secure source se random deta hai.

import secrets

print(secrets.token_hex(8))          # Output: random 16 hex characters (e.g. 'a3f91c07d2b84e56')
print(secrets.randbelow(10))         # Output: random 0 se 9
print(secrets.choice("abcdef"))      # Output: random character

# Secure password generate karna
import string
alphabet = string.ascii_letters + string.digits
password = "".join(secrets.choice(alphabet) for _ in range(10))
print(password)                      # Output: random 10 character password

secure_rng = random.SystemRandom()
print(secure_rng.randint(1, 100))    # Output: random (secure)


# ============================================================
# Common Errors
# ============================================================

import random

try:
    random.randint(5, 1)
except ValueError as e:
    print("Error:", e)               # Output: Error: empty range in randrange(5, 2)

try:
    random.choice([])
except IndexError as e:
    print("Error:", e)               # Output: Error: Cannot choose from an empty sequence

try:
    random.sample([1, 2], 5)
except ValueError as e:
    print("Error:", e)               # Output: Error: Sample larger than population or is negative

try:
    random.sample({1, 2}, 1)
except TypeError as e:
    print("Error:", e)               # Output: Error: Population must be a sequence.  For dicts or sets, use sorted(d).

try:
    random.shuffle((1, 2, 3))
except TypeError as e:
    print("Error:", e)               # Output: Error: 'tuple' object does not support item assignment

try:
    random.shuffle("abc")
except TypeError as e:
    print("Error:", e)               # Output: Error: 'str' object does not support item assignment


# ============================================================
# DSA / INTERVIEW SECTION
# ============================================================

# ------------------------------------------------------------
# 1. Randomized QuickSort
# ------------------------------------------------------------
# Pivot random choose karte hain, taaki sorted / reverse-sorted input pe
# worst case O(n^2) na aaye. Expected time: O(n log n).

import random

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = random.choice(arr)
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]       # duplicates handle ho jate hain
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + mid + quick_sort(right)

print(quick_sort([5, 2, 9, 1, 5, 6]))          # Output: [1, 2, 5, 5, 6, 9]


# ------------------------------------------------------------
# 2. Quickselect - Kth Largest Element
# ------------------------------------------------------------
# LeetCode: 215 Kth Largest Element in an Array
# Average O(n), sort karne (O(n log n)) se tez.
# Worst case O(n^2) (is simple version me jab sab elements same hon).
# Interview me 3-way partition ya heapq bhi bataya ja sakta hai.

import random

def find_kth_largest(nums, k):
    target = len(nums) - k             # sorted order me index

    def select(lo, hi):
        p = random.randint(lo, hi)     # random pivot
        nums[p], nums[hi] = nums[hi], nums[p]
        pivot = nums[hi]
        i = lo
        for j in range(lo, hi):
            if nums[j] < pivot:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
        nums[i], nums[hi] = nums[hi], nums[i]
        if i == target:
            return nums[i]
        if i < target:
            return select(i + 1, hi)
        return select(lo, i - 1)

    return select(0, len(nums) - 1)

print(find_kth_largest([3, 2, 1, 5, 6, 4], 2))             # Output: 5
print(find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))    # Output: 4


# ------------------------------------------------------------
# 3. Fisher-Yates Shuffle - O(n)
# ------------------------------------------------------------
# LeetCode: 384 Shuffle an Array
# Har permutation ki probability barabar hoti hai (unbiased shuffle).
# random.shuffle() internally yahi algorithm use karta hai.

import random

def fisher_yates(arr):
    for i in range(len(arr) - 1, 0, -1):
        j = random.randint(0, i)       # 0 se i (dono shamil)
        arr[i], arr[j] = arr[j], arr[i]
    return arr

print(fisher_yates([1, 2, 3, 4, 5]))   # Output: random order (e.g. [4, 1, 5, 2, 3])

# Galat tarika (biased): har i ke liye j ko poori range 0..n-1 se lena


# ------------------------------------------------------------
# 4. Reservoir Sampling
# ------------------------------------------------------------
# LeetCode: 382 Linked List Random Node, 398 Random Pick Index
# Jab stream ki length pata na ho ya memory kam ho,
# tab O(1) extra space me barabar probability se random element chunna.

import random

# 1 element chunna
def reservoir_one(stream):
    result = None
    for i, x in enumerate(stream, 1):
        if random.randint(1, i) == 1:      # i-th element ka chance 1/i
            result = x
    return result

print(reservoir_one(range(100)))           # Output: random 0 se 99

# k elements chunna
def reservoir_k(stream, k):
    res = []
    for i, x in enumerate(stream):
        if i < k:
            res.append(x)
        else:
            j = random.randint(0, i)
            if j < k:
                res[j] = x                 # purane element ko replace karo
    return res

print(reservoir_k(range(100), 5))          # Output: random 5 unique numbers


# ------------------------------------------------------------
# 5. Insert Delete GetRandom O(1)
# ------------------------------------------------------------
# LeetCode: 380 Insert Delete GetRandom O(1)
# Trick: List (random access ke liye) + Dict (index lookup ke liye)
# Delete: us element ko last wale se swap karo, phir pop() karo (O(1)).

import random

class RandomizedSet:
    def __init__(self):
        self.vals = []
        self.pos = {}                      # value -> index in vals

    def insert(self, val):
        if val in self.pos:
            return False
        self.pos[val] = len(self.vals)
        self.vals.append(val)
        return True

    def remove(self, val):
        if val not in self.pos:
            return False
        idx = self.pos[val]
        last = self.vals[-1]
        self.vals[idx] = last              # last element ko khaali jagah pe lao
        self.pos[last] = idx
        self.vals.pop()
        del self.pos[val]
        return True

    def get_random(self):
        return random.choice(self.vals)

rs = RandomizedSet()
print(rs.insert(1))                        # Output: True
print(rs.insert(2))                        # Output: True
print(rs.insert(1))                        # Output: False  (duplicate)
print(rs.remove(1))                        # Output: True
print(rs.get_random())                     # Output: 2      (ab sirf 2 bacha hai)


# ------------------------------------------------------------
# 6. Random Pick with Weight
# ------------------------------------------------------------
# LeetCode: 528 Random Pick with Weight
# Prefix sum + Binary Search (bisect). pick() O(log n).

import random
import bisect
from itertools import accumulate

class WeightedPick:
    def __init__(self, weights):
        self.prefix = list(accumulate(weights))    # [1, 4] for [1, 3]
        self.total = self.prefix[-1]

    def pick(self):
        target = random.randint(1, self.total)
        return bisect.bisect_left(self.prefix, target)

wp = WeightedPick([1, 3])
counts = [0, 0]
for _ in range(10000):
    counts[wp.pick()] += 1
print(counts)                              # Output: random (e.g. [2490, 7510]) ~ 25% aur 75%


# ------------------------------------------------------------
# 7. Implement rand10() using rand7() - Rejection Sampling
# ------------------------------------------------------------
# LeetCode: 470 Implement Rand10() Using Rand7()
# Idea: (rand7() - 1) * 7 + rand7() se 1..49 barabar probability me milta hai.
# 41..49 ko reject karo, baaki 1..40 se 1..10 nikalo.

import random

def rand7():
    return random.randint(1, 7)

def rand10():
    while True:
        num = (rand7() - 1) * 7 + rand7()  # 1 se 49 (uniform)
        if num <= 40:
            return (num - 1) % 10 + 1

print(rand10())                            # Output: random 1 se 10


# ------------------------------------------------------------
# 8. Random Point in a Circle - Rejection Sampling
# ------------------------------------------------------------
# LeetCode: 478 Generate Random Point in a Circle

import random

def random_point_in_circle(radius, x_center, y_center):
    while True:
        x = random.uniform(-radius, radius)
        y = random.uniform(-radius, radius)
        if x * x + y * y <= radius * radius:   # circle ke andar hai to return
            return [x_center + x, y_center + y]

print(random_point_in_circle(1, 0, 0))     # Output: random point (e.g. [0.31, -0.62])


# ------------------------------------------------------------
# 9. Monte Carlo Simulation - Estimate pi
# ------------------------------------------------------------
# Random points daalo square me, jitne circle ke andar aaye unka ratio = pi / 4

import random

def estimate_pi(n):
    inside = 0
    for _ in range(n):
        x, y = random.random(), random.random()
        if x * x + y * y <= 1:
            inside += 1
    return 4 * inside / n

print(estimate_pi(100000))                 # Output: random ~ 3.14 (e.g. 3.1423)


# ------------------------------------------------------------
# 10. Stress Testing (Random Test Cases)
# ------------------------------------------------------------
# Contest / interview prep me apna solution brute force se compare karna.
# Random chhote test cases generate karo aur dono answers match karo.

import random

for _ in range(1000):
    arr = [random.randint(-10, 10) for _ in range(random.randint(0, 8))]
    assert quick_sort(arr[:]) == sorted(arr), arr   # galat hua to input dikha dega
print("All tests passed")                  # Output: All tests passed

# Seed set karo to failing test case dobara reproduce kar sakte ho.


# ------------------------------------------------------------
# 11. Skip List - Random Level (Coin Flip)
# ------------------------------------------------------------
# LeetCode: 1206 Design Skiplist
# Har node ka level coin flip se decide hota hai (probability 1/2).

import random

def random_level(max_level=16, p=0.5):
    level = 1
    while random.random() < p and level < max_level:
        level += 1
    return level

print(random_level())                      # Output: random (zyadatar 1 ya 2)


# ------------------------------------------------------------
# 12. Other Places Jahan random Aata Hai
# ------------------------------------------------------------
# - Randomized hashing (anti-hash tests se bachne ke liye random base/seed)
# - Karger's Min Cut Algorithm (random edge contraction)
# - Miller-Rabin primality test (random bases)
# - Randomized binary search tree / Treap (random priority)
# - Load balancing / random server selection
# - Genetic algorithms, simulated annealing


# ============================================================
# Time Complexity Cheat Sheet
# ============================================================

# random(), randint(), choice()   -> O(1)
# shuffle(list)                   -> O(n)
# sample(population, k)           -> O(k) (approx)
# choices(population, k)          -> O(k)  (weights ho to prefix sum banane me O(n) extra)
# Randomized QuickSort            -> O(n log n) expected
# Quickselect                     -> O(n) expected
# Reservoir sampling              -> O(n) time, O(k) space

'''
# ============================================================
# Quick Comparison
# ============================================================

  random()      -> Float 0.0 se 1.0 (1.0 shamil nahi)
  uniform(a, b) -> Float a se b
  randint(a, b) -> Integer a se b (b SHAMIL)
  randrange(a, b) -> Integer a se b-1 (b shamil NAHI)

  choice(seq)     -> 1 element
  choices(seq, k) -> k elements, REPEAT ho sakte hain (replacement ke saath)
  sample(seq, k)  -> k elements, REPEAT NAHI (unique), original change nahi hoti

  shuffle(list)           -> In-place, None return karta hai
  sample(list, len(list)) -> Shuffled NAYI list return karta hai

  random   -> Fast, predictable (games, simulation, DSA)
  secrets  -> Secure (password, token, OTP)

# ============================================================
# Most Important random Use-Cases
# ============================================================

                        random
                          |
      +-----------+-------+--------+-------------+
      |           |                |             |
  randint/     shuffle/         choices        random()
  randrange    sample         (weights)           |
      |           |                |         Monte Carlo
  Random pivot  Fisher-Yates   Weighted pick  Probability
  Test cases    Reservoir      Load balance   Simulation
  Dice / OTP    Lottery        Rand with wt   Skip List

# ============================================================
# Quick Revision
# ============================================================

  random()         -> Float [0.0, 1.0)
  randint(a, b)    -> Int [a, b]
  randrange(a, b)  -> Int [a, b)
  choice / choices / sample -> 1 element / k with repeat / k unique
  shuffle          -> In-place shuffle, None return
  seed             -> Same sequence dobara paane ke liye
  Random(seed)     -> Alag independent generator
  secrets          -> Security wala random

# ============================================================
# Interview Golden Rules
# ============================================================

  1. QuickSort / Quickselect me pivot random lo -> worst case avoid hota hai
  2. Shuffle ke liye Fisher-Yates ya random.shuffle -> unbiased hota hai
  3. Stream ya unknown length -> Reservoir Sampling
  4. O(1) random element + insert + delete -> List + Dict (swap with last)
  5. Weighted random -> Prefix sum + bisect (O(log n) per pick)
  6. Uniform nahi mil raha -> Rejection sampling (rand10 from rand7, circle)
  7. Randomized solution test karna ho -> seed set karo (reproducible)
  8. Solution check karna ho -> brute force se random stress test
  9. randint me dono end shamil, randrange me stop shamil nahi
  10. Security ke liye random nahi, secrets use karo

# ============================================================
# Common Mistakes
# ============================================================

  randint(5, 1)            -> ValueError (a <= b hona chahiye)
  choice([])               -> IndexError (empty sequence)
  sample([1, 2], 5)        -> ValueError (k > len)
  sample(set)              -> TypeError (Python 3.11+, list(set) karo)
  x = random.shuffle(l)    -> x None hoga (shuffle kuch return nahi karta)
  shuffle(tuple / str)     -> TypeError (immutable hai, list banao)
  choices vs sample        -> choices me repeat aata hai, sample me nahi
  random me security       -> Password / token ke liye secrets use karo
  seed bhoolna             -> Bug reproduce nahi hoga

# ============================================================
# Easy Memory Trick
# ============================================================

  randint     -> "RANDOM INTEGER, dono end shamil"
  randrange   -> "RANGE jaisa, stop shamil nahi"
  choice      -> "CHOOSE ek"
  choices     -> "CHOOSE k, repeat allowed"
  sample      -> "SAMPLE k, unique"
  shuffle     -> "SHUFFLE in-place, None return"
  seed        -> "SEED = starting point, same seed same result"

'''
