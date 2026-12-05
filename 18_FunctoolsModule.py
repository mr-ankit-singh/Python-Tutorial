# Python functools Module

# functools is a built-in Python module.
# It provides higher-order functions -> functions jo doosre functions
# pe kaam karte hain ya unhe return karte hain.
#
# Useful in:
# - Caching / Memoization
# - Function composition
# - Decorators banane me
# - Functional programming style code
# - Performance optimization


# Important Functions in functools Module
'''
  1. reduce()        -> List ko reduce karke ek single value banata hai
  2. lru_cache()      -> Function results ko cache karta hai (memoization)
  3. cache()          -> lru_cache jaisa hi, but simpler (Python 3.9+)
  4. partial()        -> Function ke kuch arguments fix kar deta hai
  5. wraps()          -> Decorator banate waqt original function ki
                          identity (name, docstring) preserve karta hai
  6. total_ordering()  -> Comparison methods automatically generate karta hai
  7. cmp_to_key()      -> Old style comparator function ko key function me convert karta hai
'''


# 1. reduce()
# List/iterable ke sabhi elements pe ek function apply karke
# unhe reduce karke ek single final value banata hai.
# Useful in:
# - Sum, product, max nikalne ke liye (custom logic ke sath)
# - Cumulative operations

from functools import reduce

numbers = [1, 2, 3, 4, 5]

result = reduce(lambda x, y: x + y, numbers)
print(result)   # Output: 15

# Kaise kaam karta hai (step by step):
# (1+2) = 3
# (3+3) = 6
# (6+4) = 10
# (10+5) = 15


# reduce() for finding maximum

from functools import reduce
numbers = [3, 7, 2, 9, 4]

maximum = reduce(lambda x, y: x if x > y else y, numbers)
print(maximum)   # Output: 9


# reduce() with initial value

from functools import reduce
numbers = [1, 2, 3]

result = reduce(lambda x, y: x + y, numbers, 100)
print(result)   # Output: 106 (100 + 1 + 2 + 3)


# ============================================================
# 2. lru_cache()
# ============================================================

# lru_cache function ke results ko cache (yaad) rakhta hai,
# taaki same input dobara aane pe function dobara run na ho,
# balki cached result seedha return ho jaye.
# LRU = Least Recently Used (jab cache full ho jata hai to
# sabse purana unused result hata diya jata hai)
#
# Useful in:
# - Recursive functions (Fibonacci, etc.)
# - Expensive/slow function calls
# - API calls jinka result baar baar same aata hai

from functools import lru_cache
import time

@lru_cache(maxsize=None)
def slow_square(n):
    time.sleep(1)   # simulate slow computation
    return n * n

print(slow_square(4))   # Takes 1 second, Output: 16
print(slow_square(4))   # Instant (cached), Output: 16


# lru_cache Example: Fibonacci (bina cache ke ye bahut slow hota hai)

from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(10))   # Output: 55
print(fibonacci(30))   # Output: 832040 (bina cache ke ye bahut slow hota)


# cache_info() -> Cache ka statistics dekhne ke liye

print(fibonacci.cache_info())
# Output: CacheInfo(hits=..., misses=..., maxsize=None, currsize=...)


# ============================================================
# 3. cache() (Python 3.9+)
# ============================================================

# cache() bilkul lru_cache(maxsize=None) jaisa hi hai,
# bas likhne me chhota aur simple hai.

from functools import cache

@cache
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(5))   # Output: 120


# ============================================================
# 4. partial()
# ============================================================

# partial() kisi function ke kuch arguments ko FIX kar deta hai,
# aur ek naya "chhota" function bana deta hai.
# Useful in:
# - Repeated function calls jisme kuch arguments hamesha same rehte hain
# - Callback functions me

from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
cube = partial(power, exponent=3)

print(square(5))   # Output: 25   (base=5, exponent=2 fixed)
print(cube(2))     # Output: 8    (base=2, exponent=3 fixed)


# partial() Example: Fixed multiplier function

from functools import partial

def multiply(x, y):
    return x * y

double = partial(multiply, 2)
triple = partial(multiply, 3)

print(double(10))   # Output: 20
print(triple(10))   # Output: 30


# ============================================================
# 5. wraps()
# ============================================================

# Jab hum decorator banate hain, to original function ka
# naam aur docstring "chhup" jaate hain (kyunki wrapper function
# unke upar overwrite ho jata hai).
# @wraps use karne se original function ki identity preserve hoti hai.

from functools import wraps

def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Function chalne se pehle kuch kaam...")
        result = func(*args, **kwargs)
        print("Function chalne ke baad kuch kaam...")
        return result
    return wrapper

@my_decorator
def greet(name):
    """Ye function kisi ko greet karta hai."""
    print(f"Hello, {name}!")

greet("Ankit")
# Output:
# Function chalne se pehle kuch kaam...
# Hello, Ankit!
# Function chalne ke baad kuch kaam...

print(greet.__name__)  # Output: greet  (agar @wraps na hota to "wrapper" print hota)
print(greet.__doc__)   # Output: Ye function kisi ko greet karta hai.


# ============================================================
# 6. total_ordering()
# ============================================================

# Agar class me __eq__ aur sirf EK comparison method (__lt__, __le__, etc.)
# define kiya hai, to total_ordering baaki sabhi comparison methods
# (>, >=, <=) automatically generate kar deta hai.
# Useful in:
# - Custom objects ko sort/compare karne ke liye

from functools import total_ordering

@total_ordering
class Student:
    def __init__(self, marks):
        self.marks = marks

    def __eq__(self, other):
        return self.marks == other.marks

    def __lt__(self, other):
        return self.marks < other.marks

s1 = Student(80)
s2 = Student(90)

print(s1 < s2)    # Output: True
print(s1 > s2)    # Output: False  (automatically generated)
print(s1 <= s2)   # Output: True   (automatically generated)
print(s1 >= s2)   # Output: False  (automatically generated)


# ============================================================
# 7. cmp_to_key()
# ============================================================

# Purane style ke comparator functions (jo -1, 0, 1 return karte hain)
# ko sorted()/sort() ke saath use karne ke liye key function me convert karta hai.

from functools import cmp_to_key

def compare(a, b):
    if a < b:
        return -1
    elif a > b:
        return 1
    else:
        return 0

numbers = [5, 2, 8, 1, 9]
sorted_numbers = sorted(numbers, key=cmp_to_key(compare))
print(sorted_numbers)   # Output: [1, 2, 5, 8, 9]

# cmp_to_key Example: Custom string sorting (length ke basis pe, phir alphabetically)

from functools import cmp_to_key

def custom_compare(a, b):
    if len(a) != len(b):
        return len(a) - len(b)
    if a < b:
        return -1
    elif a > b:
        return 1
    return 0

words = ["banana", "kiwi", "apple", "fig", "date"]
sorted_words = sorted(words, key=cmp_to_key(custom_compare))
print(sorted_words)
# Output: ['fig', 'kiwi', 'date', 'apple', 'banana']


# ============================================================
# Real DSA Example 1: Fibonacci with Memoization (lru_cache)
# ============================================================

from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(35))   # Fast, cache ki wajah se

# Note: Bina lru_cache ke, fib(35) bahut slow chalega
# kyunki normal recursion me same values baar baar calculate hoti hain.


# ============================================================
# Real DSA Example 2: Sum of List using reduce()
# ============================================================

from functools import reduce

numbers = [10, 20, 30, 40]
total = reduce(lambda acc, x: acc + x, numbers)
print(total)   # Output: 100


# ============================================================
# Real DSA Example 3: Function Factory using partial()
# ============================================================

from functools import partial

def power(base, exponent):
    return base ** exponent

# "Fixed exponent" wale functions bana lo, jaise cube-checker
is_cube_root_needed = partial(power, exponent=3)
print(is_cube_root_needed(4))   # Output: 64


# ============================================================
# Quick Comparison
# ============================================================

# reduce()          -> Iterable ko ek single value me reduce karta hai
# lru_cache()       -> Function ke results cache karta hai (memoization)
# cache()           -> lru_cache(maxsize=None) ka simple version
# partial()         -> Function ke kuch arguments fix karta hai
# wraps()           -> Decorator me original function ki identity preserve karta hai
# total_ordering()  -> Comparison methods auto-generate karta hai
# cmp_to_key()      -> Old comparator ko key function me convert karta hai


# ============================================================
# Most Important functools Use-Cases
# ============================================================

#                     functools
#                         |
#        +----------------+-----------------+
#        |                |                 |
#   lru_cache/cache    reduce/partial     wraps/total_ordering
#        |                |                 |
#   Memoization       Aggregation       Decorators &
#   (DP, Recursion)   Fixed Args        Custom Class Sorting


# ============================================================
# Quick Revision
# ============================================================

# reduce()
#     -> Iterable ko single value me reduce karna
#
# lru_cache() / cache()
#     -> Function results ko memoize/cache karna
#
# partial()
#     -> Kuch arguments fix karke naya function banana
#
# wraps()
#     -> Decorator me original function identity preserve karna
#
# total_ordering()
#     -> Ek comparison method se baaki sab generate karna
#
# cmp_to_key()
#     -> Old comparator function ko sorted() ke sath use karna


# ============================================================
# Easy Memory Trick
# ============================================================

# reduce          -> "COMBINE ALL"
# lru_cache/cache -> "REMEMBER RESULT"
# partial         -> "FIX SOME ARGS"
# wraps           -> "KEEP IDENTITY"
# total_ordering  -> "AUTO COMPARE"
# cmp_to_key      -> "OLD COMPARE TO NEW"
