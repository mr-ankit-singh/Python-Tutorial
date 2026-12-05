# DSA: Bit Manipulation (Deep Dive) - Concepts, Operators, Tricks, Interview Questions

# Bit Manipulation ka matlab hai numbers ko unke BINARY (0s and 1s)
# representation ke LEVEL pe directly MANIPULATE karna. Ye BAHUT
# FAST hota hai (hardware-level operations), aur kai problems ko
# NORMAL approach se BAHUT KAM time/space me solve kar deta hai.


# ============================================================
# PART 1: Binary Number System - Quick Recap
# ============================================================

# Decimal 13 = Binary 1101
#   1101
#   ↓↓↓↓
#   8421  <- position values (2³, 2², 2¹, 2⁰)
#
# 1*8 + 1*4 + 0*2 + 1*1 = 8+4+0+1 = 13

# Python me binary dekhne ke liye:
print(bin(13))     # Output: 0b1101 ("0b" prefix batata hai ye binary hai)
print(bin(5))      # Output: 0b101
print(int("1101", 2))   # Output: 13 (binary string ko decimal me convert)

# NEGATIVE numbers "Two's Complement" me store hote hain (advanced concept,
# lekin Python me integers ki size UNLIMITED hai isliye thoda alag
# tarike se handle hote hain internally - practical use ke liye
# upar wala concept hi kaafi hai)


# ============================================================
# PART 2: Bitwise Operators (SABSE ZAROORI - Ye Yaad Rakho)
# ============================================================

a = 12   # Binary: 1100
b = 10   # Binary: 1010

# 1. AND (&) -> Dono bits 1 hon TABHI result 1 hoga
print(a & b)    # Output: 8   (1100 & 1010 = 1000)

# 2. OR (|) -> Koi EK bhi bit 1 ho to result 1 hoga
print(a | b)    # Output: 14  (1100 | 1010 = 1110)

# 3. XOR (^) -> Bits ALAG hon (ek 0, ek 1) TABHI result 1 hoga
print(a ^ b)    # Output: 6   (1100 ^ 1010 = 0110)

# 4. NOT (~) -> Saari bits ULTI kar deta hai (0->1, 1->0)
print(~a)       # Output: -13 (Two's complement ki wajah se: ~x = -(x+1))

# 5. LEFT SHIFT (<<) -> Bits ko LEFT shift karta hai (har shift = *2)
print(a << 1)   # Output: 24  (1100 -> 11000, matlab 12*2)
print(a << 2)   # Output: 48  (12 * 2² = 12*4)

# 6. RIGHT SHIFT (>>) -> Bits ko RIGHT shift karta hai (har shift = //2)
print(a >> 1)   # Output: 6   (1100 -> 0110, matlab 12//2)
print(a >> 2)   # Output: 3   (12 // 2² = 12//4)


# ============================================================
# PART 3: XOR - SABSE POWERFUL Operator (Special Properties)
# ============================================================

# XOR ki 3 IMPORTANT properties hain jo bahut saari problems solve karti hain:

# Property 1: x ^ x = 0 (khud ke sath XOR = 0)
print(5 ^ 5)    # Output: 0

# Property 2: x ^ 0 = x (0 ke sath XOR = wahi number)
print(5 ^ 0)    # Output: 5

# Property 3: XOR is COMMUTATIVE and ASSOCIATIVE (order matter nahi karta)
# a ^ b ^ a = b  (kyunki a^a = 0, aur 0^b = b)
print(3 ^ 7 ^ 3)   # Output: 7

# ISI PROPERTY se "Find the Single Number" jaisi problems solve hoti hain
# (aage dekhenge)


# ============================================================
# PART 4: Bit Manipulation TRICKS (BAHUT IMPORTANT - Yaad rakho)
# ============================================================

# TRICK 1: Check if a number is EVEN or ODD
def is_even(n):
    return (n & 1) == 0   # LAST bit check karo (0=even, 1=odd)

print(is_even(4))   # Output: True
print(is_even(7))   # Output: False
# WHY: Har EVEN number ka LAST bit 0 hota hai, ODD ka 1

# EXAMPLE 1: n = 4 (EVEN number)
#     4  in binary =  0100
#     1  in binary =  0001
#     AND karo:       ----
#                      0000   <- Last bit 0 aayi
# EXAMPLE 2: n = 7 (ODD number)
#     7  in binary =  0111
#     1  in binary =  0001
#     AND karo:       ----
#                      0001   <- Last bit 1 aayi
#

# TRICK 2: Get the i-th bit of a number
def get_bit(n, i):
    return (n >> i) & 1

print(get_bit(12, 2))   # Output: 1 (12 = 1100, index 2 se = 1)
print(get_bit(12, 0))   # Output: 0 (LAST bit)


# TRICK 3: Set the i-th bit (make it 1)
def set_bit(n, i):
    return n | (1 << i)

print(bin(set_bit(8, 1)))   # Output: 0b1010 (8=1000, index 1 SET kiya -> 1010=10)


# TRICK 4: Clear the i-th bit (make it 0)
def clear_bit(n, i):
    return n & ~(1 << i)

print(bin(clear_bit(15, 1)))   # Output: 0b1101 (15=1111, index 1 CLEAR kiya -> 1101=13)


# TRICK 5: Toggle the i-th bit (0->1 or 1->0)
def toggle_bit(n, i):
    return n ^ (1 << i)

print(bin(toggle_bit(10, 0)))   # Output: 0b1011 (10=1010, index 0 toggle -> 1011=11)


# TRICK 6: Check if a number is POWER OF 2 (BAHUT COMMON QUESTION)
def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0

print(is_power_of_two(16))   # Output: True  (16=10000, 15=01111, AND=0)
print(is_power_of_two(18))   # Output: False
# WHY: Power of 2 numbers me SIRF EK bit SET (1) hoti hai (jaise 8=1000).
# "n-1" us bit ko 0 kar deta hai aur SAARI right wali bits ko 1 kar deta hai
# (8-1=7=0111). Inka AND HAMESHA 0 hoga POWER OF 2 ke liye.


# TRICK 7: Count number of SET BITS (1s) - "Hamming Weight"

# ---- BRUTE FORCE: Har bit check karo ----
def count_set_bits_brute(n):
    count = 0
    while n:
        count += n & 1
        n >>= 1
    return count

print(count_set_bits_brute(7))   # Output: 3 (111 me teen 1 hain)

# ---- OPTIMIZED: Brian Kernighan's Algorithm - O(number of set bits) ----
def count_set_bits_optimized(n):
    count = 0
    while n:
        n &= (n - 1)   # Ye HAMESHA sabse RIGHT wali SET bit ko 0 kar deta hai
        count += 1
    return count

print(count_set_bits_optimized(7))   # Output: 3
# WHY FASTER: Agar number me SIRF FEW bits set hain (jaise 1000000001),
# to brute force 10 baar loop chalega, lekin Brian Kernighan sirf
# 2 baar (jitni SET bits hain utni hi baar) - baaki 0 wale bits SKIP ho jaate hain

# Python built-in tarika (Python 3.10+):
print((7).bit_count())   # Output: 3
# Purane Python versions me: bin(7).count('1')
print(bin(7).count('1'))   # Output: 3


# TRICK 8: Swap two numbers WITHOUT a temporary variable (XOR Swap)
def swap_without_temp(a, b):
    a = a ^ b
    b = a ^ b   # ab b = (a^b)^b = a (original a)
    a = a ^ b   # ab a = (a^b)^a = b (original b)
    return a, b

print(swap_without_temp(5, 10))   # Output: (10, 5)
# NOTE: Python me a, b = b, a hi normally use karte hain (zyada readable),
# ye XOR trick mostly INTERVIEW/C-jaisi languages me poochha jata hai


# ============================================================
# PART 5: Important Interview Questions (with Brute Force vs Optimized)
# ============================================================

# Q1: Find the SINGLE NUMBER (sab elements DOUBLE hain, ek SINGLE hai)

# ---- BRUTE FORCE: Counter/Hashing use karo - O(n) time, O(n) space ----
from collections import Counter

def single_number_brute(arr):
    freq = Counter(arr)
    for num, count in freq.items():
        if count == 1:
            return num

print(single_number_brute([4, 1, 2, 1, 2]))   # Output: 4

# ---- OPTIMIZED: XOR trick - O(n) time, O(1) SPACE (no extra memory!) ----
def single_number_optimized(arr):
    result = 0
    for num in arr:
        result ^= num   # Saare DOUBLE numbers CANCEL out ho jaate hain (x^x=0)
    return result

print(single_number_optimized([4, 1, 2, 1, 2]))   # Output: 4
# WHY: XOR karne se 1^1=0, 2^2=0, sirf 4 bacha rehta hai (0^4=4)
# YE EK BAHUT FAMOUS Bit Manipulation optimization hai


# Q2: Find the ONLY NON-repeating number jab DO numbers SINGLE hon (baaki double)
def two_single_numbers(arr):
    xor_all = 0
    for num in arr:
        xor_all ^= num   # Ye dono SINGLE numbers ka XOR dega (a ^ b)

    # Ek bit dhundo jaha a aur b ALAG hain (rightmost set bit)
    rightmost_set_bit = xor_all & (-xor_all)

    num1, num2 = 0, 0
    for num in arr:
        if num & rightmost_set_bit:
            num1 ^= num
        else:
            num2 ^= num

    return num1, num2

print(two_single_numbers([1, 2, 1, 3, 2, 5]))   # Output: (3, 5) (order vary ho sakta)


# Q3: Count Total Set Bits from 1 to N
def count_total_set_bits(n):
    total = 0
    for i in range(1, n + 1):
        total += bin(i).count('1')
    return total

print(count_total_set_bits(5))   # Output: 7 (1=1,2=10,3=11,4=100,5=101 -> 1+1+2+1+2=7)


# Q4: Check if two numbers have OPPOSITE SIGNS (bina if-else comparison ke)
def opposite_signs(a, b):
    return (a ^ b) < 0   # Agar signs ALAG hain, to XOR ka MSB (sign bit) 1 hoga (negative)

print(opposite_signs(5, -3))   # Output: True
print(opposite_signs(5, 3))    # Output: False


# Q5: Find the MISSING NUMBER (1 to N range me se ek gayab hai)

# ---- BRUTE FORCE: Sum formula use karo ----
def missing_number_brute(arr, n):
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(arr)

print(missing_number_brute([1, 2, 4, 5], 5))   # Output: 3

# ---- OPTIMIZED: XOR trick (OVERFLOW ka risk NAHI hota bade numbers me) ----
def missing_number_xor(arr, n):
    xor_result = 0
    for i in range(1, n + 1):
        xor_result ^= i
    for num in arr:
        xor_result ^= num
    return xor_result

print(missing_number_xor([1, 2, 4, 5], 5))   # Output: 3
# WHY BETTER: Sum approach me BAHUT bade numbers ke sath INTEGER
# OVERFLOW ka risk hota hai (C/Java jaisi languages me) - XOR me
# ye problem NAHI aati (Python me integer overflow nahi hota, lekin
# concept OTHER languages ke liye important hai)


# Q6: Reverse Bits of a Number (32-bit integer)
def reverse_bits(n):
    result = 0
    for i in range(32):
        bit = (n >> i) & 1
        result |= (bit << (31 - i))
    return result

print(reverse_bits(43261596))   # Output: 964176192


# Q7: Find the Only Number that DOESN'T Appear THRICE (others appear 3 times)
def single_number_thrice(arr):
    ones, twos = 0, 0
    for num in arr:
        ones = (ones ^ num) & ~twos
        twos = (twos ^ num) & ~ones
    return ones

print(single_number_thrice([2, 2, 3, 2]))   # Output: 3
# NOTE: Ye ADVANCED bit manipulation hai - "ones" aur "twos" state machine
# bana ke track karte hain ki kaunsi bit 1 BAAR aayi hai aur kaunsi 2 BAAR


# Q8: Add Two Numbers WITHOUT using + or - operator
def add_without_plus(a, b):
    while b != 0:
        carry = a & b          # CARRY nikalo (dono jagah 1 ho)
        a = a ^ b               # SUM nikalo bina carry ke (XOR)
        b = carry << 1          # Carry ko LEFT shift karke agli position pe le jao
    return a

print(add_without_plus(5, 3))   # Output: 8
# WHY: Ye bilkul WAISE hi kaam karta hai jaise HAAND se BINARY ADDITION
# karte hain - XOR = sum bina carry, AND<<1 = carry


# Q9: Find Position of the ONLY Set Bit
def position_of_set_bit(n):
    if n <= 0 or (n & (n - 1)) != 0:
        return -1   # ye check karta hai ki SIRF EK bit set hai (power of 2)
    position = 0
    while n > 1:
        n >>= 1
        position += 1
    return position + 1   # 1-indexed position

print(position_of_set_bit(16))   # Output: 5 (16 = 10000, 5th position se set hai)


# Q10: Generate All Subsets using Bit Manipulation (Bitmasking - IMPORTANT PATTERN)
def subsets_bitmask(nums):
    n = len(nums)
    result = []

    # 0 se (2^n - 1) tak har number ek "SUBSET" represent karta hai
    for mask in range(1 << n):   # 1<<n = 2^n
        subset = []
        for i in range(n):
            if mask & (1 << i):   # Agar i-th bit SET hai, to nums[i] is subset me hai
                subset.append(nums[i])
        result.append(subset)

    return result

print(subsets_bitmask([1, 2, 3]))
# Output: [[], [1], [2], [1,2], [3], [1,3], [2,3], [1,2,3]]
# EXPLANATION: mask=0(000)->[], mask=1(001)->[1], mask=2(010)->[2],
# mask=3(011)->[1,2], mask=5(101)->[1,3], mask=7(111)->[1,2,3]
# YE Backtracking wale subsets() approach ka BAHUT FAST alternative hai!


# ============================================================
# PART 6: Bitmasking - Advanced Concept (DP + Bit Manipulation)
# ============================================================

# Bitmasking ka use hota hai jab humein "STATE" ko represent karna ho
# ki KAUN SE elements already "USED/VISITED" hain - ek SINGLE INTEGER me!
# Ye Dynamic Programming ke sath COMBINE hota hai advanced problems me
# (jaise Traveling Salesman Problem - TSP)

# Example: 5 cities hain, "mask=01011" ka matlab:
# City 0 -> visited (rightmost bit = 1)
# City 1 -> visited
# City 2 -> NOT visited
# City 3 -> visited
# City 4 -> NOT visited

def is_city_visited(mask, city):
    return (mask >> city) & 1

def mark_city_visited(mask, city):
    return mask | (1 << city)

mask = 0
mask = mark_city_visited(mask, 0)
mask = mark_city_visited(mask, 2)
print(bin(mask))                    # Output: 0b101
print(is_city_visited(mask, 2))     # Output: 1 (True)
print(is_city_visited(mask, 1))     # Output: 0 (False)

# USE CASE: Traveling Salesman Problem (TSP), assignment problems,
# "kitne tareeke se N items ko groups me baant sakte hain" jaisi DP problems


# ============================================================
# PART 7: Time Complexity of Bit Manipulation Operations
# ============================================================

# Operation                     Time Complexity
# ---------------------------------------------
# AND, OR, XOR, NOT                 O(1)
# Left/Right Shift                  O(1)
# Check/Set/Clear/Toggle bit        O(1)
# Count Set Bits (brute)            O(log n) = O(number of bits)
# Count Set Bits (Brian Kernighan)  O(number of SET bits) - FASTER agar bits kam hon
# Generate all subsets (bitmask)    O(2^n)


# ============================================================
# PART 8: Use Cases (Kab Bit Manipulation Use Karein)
# ============================================================

# - MEMORY OPTIMIZATION (flags ko ek hi integer me store karna, boolean
#   array ki jagah)
# - FAST arithmetic (multiplication/division by 2 -> shift operators)
# - Cryptography aur Hashing algorithms
# - Finding UNIQUE/DUPLICATE elements (XOR trick)
# - SUBSET generation (Bitmasking - Backtracking se FASTER)
# - Dynamic Programming with STATE compression (TSP jaisi problems)
# - Networking (IP addresses, Subnet masks - bitwise operations)
# - Graphics/Color manipulation (RGB values shift/mask karke nikalna)
# - Competitive Programming (fast operations, chhota code)


# ============================================================
# PART 9: IMPORTANT POINTS - Mistakes/Gotchas to Remember
# ============================================================

# POINT 1: `n & (n-1)` DO CHEEZON ke liye use hota hai:
#          1. Power of 2 check karna (result == 0 to power of 2 hai)
#          2. Rightmost set bit ko CLEAR karna (Brian Kernighan's algo)

# POINT 2: `n & (-n)` RIGHTMOST SET BIT ko ISOLATE karta hai
#          (baaki sab bits 0 ho jaati hain) - Two Single Numbers
#          jaisi problems me ye use hota hai

# POINT 3: XOR trick "Single Number" problems me BAHUT common hai -
#          jab bhi "sab elements PAIR me hain, ek AKELA hai" jaisa
#          pattern dikhe, XOR socho

# POINT 4: Left Shift (<<) = MULTIPLY by 2^k, Right Shift (>>) = DIVIDE
#          by 2^k (integer division) - ye NORMAL */÷ operators se
#          FASTER hote hain (hardware level pe)

# POINT 5: Python me INTEGER OVERFLOW nahi hota (unlimited precision),
#          lekin OTHER languages (C, Java - 32-bit integers) me bit
#          manipulation karte waqt OVERFLOW ka DHYAN rakhna padta hai

# POINT 6: NOT operator (~) Python me EXPECTED se DIFFERENT result
#          de sakta hai kyunki Python NEGATIVE numbers ko infinite
#          precision Two's Complement me treat karta hai - ~n = -(n+1)
#          hamesha yaad rakhna


# ============================================================
# Quick Revision
# ============================================================

# Bitwise Operators
#     -> AND(&), OR(|), XOR(^), NOT(~), Left Shift(<<), Right Shift(>>)
#
# XOR Properties
#     -> x^x=0, x^0=x, commutative/associative - "Single Number" problems ki KEY
#
# Common Tricks
#     -> is_power_of_two: n & (n-1) == 0
#        count_set_bits: Brian Kernighan's n &= (n-1)
#        isolate rightmost bit: n & (-n)
#
# Bitmasking
#     -> Subsets generation, DP state compression (TSP)


# ============================================================
# Easy Memory Trick
# ============================================================

# AND (&)            -> "BOTH MUST BE 1"
# OR (|)             -> "EITHER CAN BE 1"
# XOR (^)            -> "DIFFERENT BITS ONLY"
# Left Shift (<<)    -> "MULTIPLY BY 2"
# Right Shift (>>)   -> "DIVIDE BY 2"
# n & (n-1)          -> "CLEAR RIGHTMOST SET BIT / POWER OF 2 CHECK"
# n & (-n)           -> "ISOLATE RIGHTMOST SET BIT"
# Single Number      -> "XOR EVERYTHING - PAIRS CANCEL OUT"
# Bitmasking         -> "REPRESENT STATE/SUBSET AS ONE INTEGER"
