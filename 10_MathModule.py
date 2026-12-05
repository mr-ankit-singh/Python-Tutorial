# Python math Module

# math is a built-in Python module.
# It provides mathematical functions and constants
# (sqrt, ceil, floor, gcd, factorial, log, pi, inf etc.)
# mainly used in calculations, number theory problems aur DSA / interview questions.
#
# Note: abs(), round(), pow(), divmod(), min(), max(), sum() built-in functions hain,
# inke liye "import math" ki zarurat nahi hoti.
# Note: math module sirf real numbers ke liye hai. Complex numbers ke liye "cmath" module hota hai.


# Important Functions / Constants in math Module
'''
  1. Constants          -> pi, e, tau, inf, nan
  2. Rounding           -> ceil, floor, trunc
  3. Power & Roots      -> sqrt, isqrt, pow, cbrt, exp
  4. Logarithm          -> log, log2, log10
  5. Number Theory      -> gcd, lcm, factorial, comb, perm
  6. Aggregation        -> prod, fsum
  7. Float Helpers      -> fabs, fmod, modf, isclose, isnan, isinf, isfinite, copysign
  8. Geometry           -> dist, hypot
  9. Trigonometry       -> sin, cos, tan, atan2, degrees, radians
'''


# ============================================================
# 1. Constants
# ============================================================

# pi   -> 3.14159... (circle ka ratio)
# e    -> 2.71828... (Euler's number)
# tau  -> 2 * pi
# inf  -> Infinity (DSA me min/max initial value ke liye bahut use hota hai)
# nan  -> Not a Number

import math

print(math.pi)      # Output: 3.141592653589793
print(math.e)       # Output: 2.718281828459045
print(math.tau)     # Output: 6.283185307179586
print(math.inf)     # Output: inf
print(-math.inf)    # Output: -inf
print(math.nan)     # Output: nan

# nan kisi ke barabar nahi hota, khud ke bhi nahi
print(math.nan == math.nan)     # Output: False
print(math.isnan(math.nan))     # Output: True

# inf ka comparison
print(5 < math.inf)             # Output: True
print(-5 > -math.inf)           # Output: True


# ============================================================
# 2. Rounding: ceil(), floor(), trunc()
# ============================================================

# ceil(x)   -> Upar ki taraf round karta hai (next bada integer)
# floor(x)  -> Neeche ki taraf round karta hai (pichla chhota integer)
# trunc(x)  -> Decimal part kaat deta hai (zero ki taraf round)
# Teeno integer return karte hain.

import math

print(math.ceil(2.1))      # Output: 3
print(math.ceil(-2.1))     # Output: -2

print(math.floor(2.9))     # Output: 2
print(math.floor(-2.1))    # Output: -3

print(math.trunc(2.9))     # Output: 2
print(math.trunc(-2.9))    # Output: -2    (floor(-2.9) = -3 hota, yahan fark hai)

# Built-in round() - "Banker's rounding" use karta hai (nearest EVEN number)
print(round(2.5))          # Output: 2     (3 nahi!)
print(round(3.5))          # Output: 4
print(round(2.675, 2))     # Output: 2.67  (float precision ki wajah se 2.68 nahi)

# int() bhi trunc ki tarah kaam karta hai
print(int(-2.9))           # Output: -2


# ============================================================
# 3. Power & Roots: sqrt(), isqrt(), pow(), cbrt(), exp()
# ============================================================

# sqrt(x)   -> Square root (hamesha float return karta hai)
# isqrt(n)  -> Integer square root = floor(sqrt(n)), EXACT (Python 3.8+)
# pow(x, y) -> x ki power y (hamesha float return karta hai)
# cbrt(x)   -> Cube root (Python 3.11+, float hai, to cbrt(27) 3.0000000000000004 aa sakta hai)
# exp(x)    -> e ki power x

import math

print(math.sqrt(16))       # Output: 4.0
print(math.isqrt(17))      # Output: 4       (sqrt(17) = 4.12, floor = 4)
print(math.pow(2, 3))      # Output: 8.0
print(2 ** 3)              # Output: 8       (** operator int deta hai)
print(math.exp(1))         # Output: 2.718281828459045

# math.pow vs ** operator
# math.pow  -> float, bade numbers pe OverflowError de sakta hai
# **        -> int (exact), Python ints ki koi limit nahi
print(math.pow(2, 1000))   # Output: 1.0715086071862673e+301
print(len(str(2 ** 1000))) # Output: 302   (exact integer, 302 digits ka)
# math.pow(2, 2000)        # OverflowError: math range error
print(len(str(2 ** 2000))) # Output: 603   (** me koi error nahi)


# ============================================================
# 4. Logarithm: log(), log2(), log10()
# ============================================================

# log(x)        -> Natural log (base e)
# log(x, base)  -> Custom base
# log2(x)       -> Base 2
# log10(x)      -> Base 10

import math

print(math.log(math.e))     # Output: 1.0
print(math.log2(8))         # Output: 3.0
print(math.log10(1000))     # Output: 3.0
print(math.log(8, 2))       # Output: 3.0

# DANGER: log(x, base) me float precision error aa sakta hai
print(math.log(1000, 10))   # Output: 2.9999999999999996  (3.0 nahi!)
print(math.log(243, 3))     # Output: 4.999999999999999   (5.0 nahi!)
# Isliye "power of 3" jaise checks me log use mat karo (DSA section me dekho)

# math.log(0)               # ValueError: math domain error
# math.log(-5)              # ValueError: math domain error


# ============================================================
# 5. Number Theory: gcd(), lcm(), factorial(), comb(), perm()
# ============================================================

# gcd(a, b, ...)  -> Greatest Common Divisor (HCF)
# lcm(a, b, ...)  -> Least Common Multiple (Python 3.9+)
# factorial(n)    -> n! (n ek non-negative integer hona chahiye)
# comb(n, k)      -> nCk = Combinations (order matter nahi karta)
# perm(n, k)      -> nPk = Permutations (order matter karta hai)

import math

print(math.gcd(12, 18))           # Output: 6
print(math.gcd(12, 18, 24))       # Output: 6    (multiple arguments, Python 3.9+)
print(math.gcd(0, 5))             # Output: 5
print(math.lcm(4, 6))             # Output: 12
print(math.lcm(12, 18, 24))       # Output: 72

print(math.factorial(5))          # Output: 120
print(math.factorial(0))          # Output: 1

print(math.comb(5, 2))            # Output: 10   (5C2)
print(math.comb(3, 5))            # Output: 0    (k > n ho to 0, error nahi)
print(math.perm(5, 2))            # Output: 20   (5P2 = 5 * 4)
print(math.perm(5))               # Output: 120  (k na do to n! milta hai)

# Relation: lcm(a, b) = (a * b) // gcd(a, b)
a, b = 12, 18
print(a * b // math.gcd(a, b))    # Output: 36

# Empty arguments
print(math.gcd())                 # Output: 0
print(math.lcm())                 # Output: 1


# ============================================================
# 6. Aggregation: prod(), fsum()
# ============================================================

# prod(iterable, start=1)  -> Sab elements ka product
# fsum(iterable)           -> Float values ka accurate sum

import math

print(math.prod([1, 2, 3, 4]))    # Output: 24
print(math.prod([]))              # Output: 1     (empty ka product 1)
print(math.prod([2, 3], start=10))# Output: 60

# fsum precision loss se bachata hai (purane Python me sum() 0.9999999999999999 deta tha)
print(math.fsum([0.1] * 10))      # Output: 1.0


# ============================================================
# 7. Float Helpers: fabs, fmod, modf, isclose, isnan, isinf, isfinite, copysign
# ============================================================

# fabs(x)           -> Absolute value (hamesha float)
# fmod(x, y)        -> C-style remainder (sign x ka hota hai)
# modf(x)           -> (fractional part, integer part)
# isclose(a, b)     -> Do floats approx barabar hain ya nahi
# isnan / isinf / isfinite -> Special values check
# copysign(x, y)    -> x ki magnitude, y ka sign

import math

print(math.fabs(-5))               # Output: 5.0
print(abs(-5))                     # Output: 5      (built-in abs int deta hai)

# % operator vs fmod (negative numbers me fark)
print(-7 % 3)                      # Output: 2      (Python: result divisor ke sign ka)
print(math.fmod(-7, 3))            # Output: -1.0   (C/Java jaisa: result x ke sign ka)

print(math.modf(3.75))             # Output: (0.75, 3.0)

# Float comparison kabhi == se mat karo
print(0.1 + 0.2 == 0.3)            # Output: False
print(math.isclose(0.1 + 0.2, 0.3))# Output: True

# 0 ke paas compare karna ho to abs_tol do
print(math.isclose(0, 1e-12))                  # Output: False
print(math.isclose(0, 1e-12, abs_tol=1e-9))    # Output: True

print(math.isfinite(5))            # Output: True
print(math.isinf(math.inf))        # Output: True
print(math.copysign(5, -1))        # Output: -5.0


# ============================================================
# 8. Geometry: dist(), hypot()
# ============================================================

# dist(p, q)   -> Do points ke beech Euclidean distance (Python 3.8+)
# hypot(*args) -> sqrt(x*x + y*y + ...) = origin se distance

import math

print(math.dist((0, 0), (3, 4)))      # Output: 5.0
print(math.dist((1, 2, 3), (4, 6, 3)))# Output: 5.0   (3D points bhi chalte hain)
print(math.hypot(3, 4))               # Output: 5.0


# ============================================================
# 9. Trigonometry: sin, cos, tan, atan2, degrees, radians
# ============================================================

# Saare trig functions RADIANS me kaam karte hain, degrees me nahi.
# degrees(x) -> radians ko degrees me badalta hai
# radians(x) -> degrees ko radians me badalta hai
# atan2(y, x) -> Point (x, y) ka sahi angle (sab quadrants me)

import math

print(math.sin(math.pi / 2))      # Output: 1.0
print(math.cos(0))                # Output: 1.0
print(math.degrees(math.pi))      # Output: 180.0
print(math.radians(180))          # Output: 3.141592653589793
print(math.atan2(1, 1))           # Output: 0.7853981633974483  (45 degree)

# sin(180 degree) exact 0 nahi aata (float precision)
print(math.sin(math.pi))          # Output: 1.2246467991473532e-16  (almost 0)
print(math.sin(math.radians(30))) # Output: 0.49999999999999994 (0.5 ke kareeb)


# ============================================================
# Common Errors (Domain Errors)
# ============================================================

import math

try:
    math.sqrt(-1)
except ValueError as e:
    print("Error:", e)             # Output: Error: math domain error

try:
    math.log(0)
except ValueError as e:
    print("Error:", e)             # Output: Error: math domain error

try:
    math.factorial(-1)
except ValueError as e:
    print("Error:", e)             # Output: Error: factorial() not defined for negative values

try:
    math.factorial(5.5)
except TypeError as e:
    print("Error:", e)             # Output: Error: 'float' object cannot be interpreted as an integer

try:
    math.isqrt(-1)
except ValueError as e:
    print("Error:", e)             # Output: Error: isqrt() argument must be nonnegative

try:
    int(math.inf)
except OverflowError as e:
    print("Error:", e)             # Output: Error: cannot convert float infinity to integer


# ============================================================
# DSA / INTERVIEW SECTION
# ============================================================

# ------------------------------------------------------------
# 1. Ceil Division (bina float ke)
# ------------------------------------------------------------
# Use: pages/batches count, "minimum trips", binary search on answer
# Float division bade numbers me precision kho deta hai, isliye integer trick use karo.

import math

a, b = 7, 2
print(math.ceil(a / b))     # Output: 4     (chhote numbers ke liye theek)
print((a + b - 1) // b)     # Output: 4     (SAFE: integer trick)
print(-(-a // b))           # Output: 4     (SAFE: negative floor trick)


# ------------------------------------------------------------
# 2. Perfect Square Check  (isqrt vs sqrt)
# ------------------------------------------------------------
# LeetCode: 69 Sqrt(x), 367 Valid Perfect Square
# Bade numbers pe math.sqrt galat ho sakta hai, math.isqrt hamesha exact hai.

import math

def is_perfect_square(n):
    if n < 0:
        return False
    r = math.isqrt(n)
    return r * r == n

print(is_perfect_square(16))    # Output: True
print(is_perfect_square(15))    # Output: False

# Pitfall: sqrt bade number me round ho jata hai
n = 4503599761588224
x = n * n - 1
print(math.isqrt(x))            # Output: 4503599761588223  (sahi)
print(int(math.sqrt(x)))        # Output: 4503599761588224  (GALAT)

# Sqrt(x) problem ka seedha answer
print(math.isqrt(8))            # Output: 2


# ------------------------------------------------------------
# 3. Prime Check - O(sqrt(n))
# ------------------------------------------------------------
# Divisors hamesha pairs me aate hain, isliye sirf sqrt(n) tak check karna kaafi hai.

import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

print(is_prime(29))     # Output: True
print(is_prime(30))     # Output: False
print(is_prime(1))      # Output: False


# ------------------------------------------------------------
# 4. Sieve of Eratosthenes - O(n log log n)
# ------------------------------------------------------------
# LeetCode: 204 Count Primes
# Outer loop sirf isqrt(n) tak, inner loop i*i se start.

import math

def sieve(n):
    if n < 2:
        return []
    is_p = [True] * (n + 1)
    is_p[0] = is_p[1] = False
    for i in range(2, math.isqrt(n) + 1):
        if is_p[i]:
            for j in range(i * i, n + 1, i):
                is_p[j] = False
    return [i for i in range(n + 1) if is_p[i]]

print(sieve(30))        # Output: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


# ------------------------------------------------------------
# 5. All Divisors / Factors of n - O(sqrt(n))
# ------------------------------------------------------------

import math

def divisors(n):
    res = []
    for i in range(1, math.isqrt(n) + 1):
        if n % i == 0:
            res.append(i)
            if i != n // i:         # perfect square me duplicate se bachao
                res.append(n // i)
    return sorted(res)

print(divisors(36))     # Output: [1, 2, 3, 4, 6, 9, 12, 18, 36]


# ------------------------------------------------------------
# 6. GCD / LCM of an Array
# ------------------------------------------------------------
# LeetCode: 1979 Find GCD of Array, 2447 Subarrays with GCD

import math
from functools import reduce

arr = [12, 18, 24]
print(math.gcd(*arr))             # Output: 6    (Python 3.9+)
print(math.lcm(*arr))             # Output: 72   (Python 3.9+)
print(reduce(math.gcd, arr))      # Output: 6    (purane Python me bhi chalega)

# Manual Euclidean Algorithm - O(log(min(a, b)))
def my_gcd(a, b):
    while b:
        a, b = b, a % b
    return a

print(my_gcd(48, 18))             # Output: 6


# ------------------------------------------------------------
# 7. Modular Arithmetic (MOD = 10**9 + 7)
# ------------------------------------------------------------
# Answer bahut bada ho to "return answer % MOD" maanga jata hai.
# pow(a, b, mod) -> (a ** b) % mod, O(log b) me - built-in hai, math ka nahi

MOD = 10 ** 9 + 7

print(pow(2, 10, MOD))            # Output: 1024
print(pow(2, 100, MOD))           # Output: 976371285

# Modular Inverse (Python 3.8+): a ka inverse mod p
inv = pow(3, -1, MOD)
print(inv)                        # Output: 333333336
print(3 * inv % MOD)              # Output: 1     (a * inverse = 1 mod p)

# Division mod ho to seedha / nahi, inverse se multiply karo:
# (a / b) % MOD  ->  a * pow(b, -1, MOD) % MOD   (MOD prime ho tab)

# nCr % MOD (factorial + inverse factorial precompute)
N = 10
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv_fact = [pow(f, -1, MOD) for f in fact]

def ncr(n, r):
    if r < 0 or r > n:
        return 0
    return fact[n] * inv_fact[r] % MOD * inv_fact[n - r] % MOD

print(ncr(5, 2))                  # Output: 10

# Rules:
# (a + b) % m = ((a % m) + (b % m)) % m
# (a * b) % m = ((a % m) * (b % m)) % m
# (a - b) % m = ((a % m) - (b % m) + m) % m     (Python me % negative nahi deta, C++ me deta hai)


# ------------------------------------------------------------
# 8. Count Digits of a Number
# ------------------------------------------------------------

import math

n = 12345
print(len(str(n)))                  # Output: 5     (SAFE, sabse simple)
print(int(math.log10(n)) + 1)       # Output: 5     (chhote numbers me theek)

# Pitfall: bade number pe log10 round ho jata hai
n = 999999999999999                 # 15 nines
print(len(str(n)))                  # Output: 15    (sahi)
print(int(math.log10(n)) + 1)       # Output: 16    (GALAT)


# ------------------------------------------------------------
# 9. Power of 2 / Power of 3 Check
# ------------------------------------------------------------
# LeetCode: 231 Power of Two, 326 Power of Three

def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0      # bit trick, O(1)

print(is_power_of_two(16))      # Output: True
print(is_power_of_two(18))      # Output: False

def is_power_of_three(n):
    # 3**19 = 1162261467 (32-bit me sabse bada power of 3)
    return n > 0 and 3 ** 19 % n == 0

print(is_power_of_three(27))    # Output: True
print(is_power_of_three(45))    # Output: False

# Galat tarika: math.log(243, 3) = 4.999999999999999, to float check fail ho jata hai.


# ------------------------------------------------------------
# 10. Trailing Zeros in n! (Factorial)
# ------------------------------------------------------------
# LeetCode: 172 Factorial Trailing Zeroes
# Zeros = 10 ke factors = (2, 5) ke pairs. 5 kam hote hain, to sirf 5 gino.

def trailing_zeros(n):
    count = 0
    while n:
        n //= 5
        count += n
    return count

print(trailing_zeros(25))       # Output: 6
print(trailing_zeros(100))      # Output: 24


# ------------------------------------------------------------
# 11. Pascal's Triangle & Catalan Numbers (comb se)
# ------------------------------------------------------------
# LeetCode: 118 Pascal's Triangle, 62 Unique Paths, 96 Unique BSTs

import math

# Pascal's Triangle ki row
print([math.comb(4, k) for k in range(5)])          # Output: [1, 4, 6, 4, 1]

# Unique Paths (m x n grid, sirf right/down)
m, n = 3, 7
print(math.comb(m + n - 2, m - 1))                  # Output: 28

# Catalan Number
def catalan(n):
    return math.comb(2 * n, n) // (n + 1)

print([catalan(i) for i in range(6)])               # Output: [1, 1, 2, 5, 14, 42]


# ------------------------------------------------------------
# 12. Distance Problems (sqrt avoid karo)
# ------------------------------------------------------------
# LeetCode: 973 K Closest Points to Origin
# Compare karne ke liye sqrt ki zarurat nahi, squared distance kaafi hai (fast + exact).

import math

points = [(1, 2), (3, 4), (-1, 0)]
points.sort(key=lambda p: p[0] ** 2 + p[1] ** 2)
print(points)                   # Output: [(-1, 0), (1, 2), (3, 4)]

print(math.dist((0, 0), (3, 4)))  # Output: 5.0   (actual distance chahiye tab)


# ------------------------------------------------------------
# 13. Infinity as Initial Value
# ------------------------------------------------------------
# Min/Max, shortest path (Dijkstra), DP tables me use hota hai.

import math

min_val = math.inf
max_val = -math.inf
for x in [5, 2, 8]:
    min_val = min(min_val, x)
    max_val = max(max_val, x)
print(min_val, max_val)         # Output: 2 8

dist = [math.inf] * 5           # Dijkstra: sab nodes ki distance infinite
dist[0] = 0
print(dist)                     # Output: [0, inf, inf, inf, inf]

# math.inf == float('inf')  -> True
# Alternative: sys.maxsize (int), ya float('inf')
# int(math.inf) -> OverflowError, careful rehna


# ------------------------------------------------------------
# 14. Floor Division vs int() with Negative Numbers
# ------------------------------------------------------------
# LeetCode: 29 Divide Two Integers
# Python ka // floor karta hai, C++/Java ka / truncate karta hai.

import math

print(-7 // 2)                  # Output: -4    (floor)
print(math.floor(-7 / 2))       # Output: -4    (floor)
print(int(-7 / 2))              # Output: -3    (truncate)

# C++/Java jaisa division chahiye (zero ki taraf round):
def trunc_div(a, b):
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q

print(trunc_div(-7, 2))         # Output: -3
print(trunc_div(7, -2))         # Output: -3
print(trunc_div(7, 2))          # Output: 3


# ------------------------------------------------------------
# 15. Integer Overflow Simulation (32-bit)
# ------------------------------------------------------------
# LeetCode: 7 Reverse Integer, 8 String to Integer (atoi)
# Python me integer overflow nahi hota, to limit khud check karo.

INT_MAX = 2 ** 31 - 1           # 2147483647
INT_MIN = -2 ** 31              # -2147483648

def reverse_int(x):
    sign = -1 if x < 0 else 1
    rev = sign * int(str(abs(x))[::-1])
    return rev if INT_MIN <= rev <= INT_MAX else 0

print(reverse_int(123))         # Output: 321
print(reverse_int(-123))        # Output: -321
print(reverse_int(1534236469))  # Output: 0    (overflow ho gaya)


# ------------------------------------------------------------
# 16. Useful Formulas (loop ki jagah O(1))
# ------------------------------------------------------------

n = 100
print(n * (n + 1) // 2)                     # Output: 5050   (1 se n ka sum)
print(n * (n + 1) * (2 * n + 1) // 6)       # Output: 338350 (squares ka sum)
print((n * (n + 1) // 2) ** 2)              # Output: 25502500 (cubes ka sum)
print(2 ** 10 - 1)                          # Output: 1023   (n bits ka max value)
print((10).bit_length())                    # Output: 4      (10 = 1010, 4 bits)


# ============================================================
# Time Complexity Cheat Sheet
# ============================================================

# Euclid GCD                  -> O(log(min(a, b)))
# Prime check (isqrt loop)    -> O(sqrt(n))
# Sieve of Eratosthenes       -> O(n log log n)
# Divisors of n               -> O(sqrt(n))
# pow(a, b, mod)              -> O(log b)
# Trailing zeros in n!        -> O(log n)
# Ceil division, formulas     -> O(1)

'''
# ============================================================
# Quick Comparison
# ============================================================

  ceil(x)        -> Upar round   (2.1 -> 3,  -2.1 -> -2)
  floor(x)       -> Neeche round (2.9 -> 2,  -2.1 -> -3)
  trunc(x)       -> Decimal kaato (2.9 -> 2, -2.9 -> -2)
  round(x)       -> Nearest EVEN (2.5 -> 2,  3.5 -> 4)

  sqrt(x)        -> Float result, bade numbers me galat ho sakta hai
  isqrt(n)       -> Exact integer sqrt (floor)

  math.pow(a, b) -> Float, OverflowError ka risk
  a ** b         -> Exact int, koi limit nahi
  pow(a, b, m)   -> (a ** b) % m, fast modular power

  % operator     -> Result divisor ke sign ka   (-7 % 3 = 2)
  fmod(x, y)     -> Result x ke sign ka         (fmod(-7, 3) = -1.0)

  // operator    -> Floor karta hai             (-7 // 2 = -4)
  int(a / b)     -> Truncate karta hai          (int(-7 / 2) = -3)

# ============================================================
# Most Important math Use-Cases
# ============================================================

                        math
                          |
      +-----------+-------+--------+------------+
      |           |                |            |
  isqrt/sqrt   gcd/lcm       comb/factorial    inf
      |           |                |            |
  Prime Check  Array GCD       Pascal / nCr    Min/Max init
  Sieve        Fractions       Unique Paths    Dijkstra
  Divisors     Cycle problems  Catalan         DP tables

# ============================================================
# Quick Revision
# ============================================================

  pi, e, inf, nan      -> Constants
  ceil / floor / trunc -> Rounding (integer return karte hain)
  sqrt / isqrt         -> Square root (float / exact int)
  gcd / lcm            -> HCF / LCM (multiple arguments chalte hain)
  factorial / comb / perm -> n! / nCk / nPk
  prod / fsum          -> Product / accurate float sum
  isclose              -> Float comparison (== kabhi nahi)
  dist / hypot         -> Distance
  log / log2 / log10   -> Logarithm (log(x, base) me precision error)

# ============================================================
# Interview Golden Rules
# ============================================================

  1. Perfect square / sqrt(x) problem -> math.isqrt use karo, int(math.sqrt()) nahi
  2. Float ko == se compare mat karo -> math.isclose use karo
  3. Digits count / power check me log use mat karo -> str() ya bit trick use karo
  4. Ceil division -> (a + b - 1) // b
  5. Prime / divisors -> loop sirf isqrt(n) tak
  6. Bade answer -> pow(a, b, MOD) aur modular inverse pow(a, -1, MOD)
  7. Min/Max/Dijkstra init -> math.inf
  8. Distance compare -> squared distance, sqrt mat lo
  9. Negative division -> Python // floor karta hai, C++/Java truncate
  10. Python me integer overflow nahi hota, 32-bit limit khud check karo

# ============================================================
# Common Mistakes
# ============================================================

  sqrt(-1)            -> ValueError (negative ka sqrt)
  log(0), log(-5)     -> ValueError (log ka domain positive hai)
  factorial(-1)       -> ValueError
  factorial(5.5)      -> TypeError (integer hi chalega)
  isqrt(-1)           -> ValueError
  int(math.inf)       -> OverflowError
  math.pow(2, 2000)   -> OverflowError (2 ** 2000 chalega)
  math.nan == math.nan -> False (isnan() use karo)
  round(2.5)          -> 2 (3 nahi, banker's rounding)
  sin(180)            -> degrees nahi, radians chahiye (math.radians use karo)

# ============================================================
# Easy Memory Trick
# ============================================================

  ceil   -> "CEILING = chhat, upar"
  floor  -> "FLOOR = farsh, neeche"
  trunc  -> "TRUNCATE = kaat do"
  isqrt  -> "INTEGER SQRT = exact, floor wala"
  gcd    -> "GREATEST COMMON DIVISOR = sabse bada common bhajak"
  lcm    -> "LCM = a * b // gcd"
  inf    -> "INFINITY = sabse bada number"

'''
