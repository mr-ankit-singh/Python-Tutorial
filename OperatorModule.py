# Python operator Module

# operator is a built-in Python module.
# It provides FUNCTION versions of Python's operators (+, -, *, ==, [], etc.)
# Matlab: a + b ko operator.add(a, b) ki tarah function bana ke de deta hai.
#
# Kyun chahiye?
# Jab operator ko kisi function ke ANDAR pass karna ho (map, reduce, sorted, accumulate...),
# tab + ya [] seedha pass nahi kar sakte, lekin operator.add ya itemgetter pass kar sakte hain.
#
# Note: lambda a, b: a + b  ke bajay  operator.add  likhna chhota, readable aur thoda fast hota hai.
# Note: operator.itemgetter, attrgetter, methodcaller sabse zyada use hote hain (sorting me).


# Important Functions in operator Module
'''
  1. Arithmetic     -> add, sub, mul, truediv, floordiv, mod, pow, neg, abs
  2. Comparison     -> lt, le, eq, ne, ge, gt
  3. Logical        -> not_, truth, is_, is_not
  4. Bitwise        -> and_, or_, xor, invert, lshift, rshift
  5. Sequence       -> concat, contains, countOf, indexOf, getitem, setitem, delitem
  6. itemgetter     -> Index / key se value nikalta hai (obj[i])
  7. attrgetter     -> Attribute nikalta hai (obj.attr)
  8. methodcaller   -> Method call karta hai (obj.method())
  9. In-place       -> iadd, isub, imul, iconcat ... (+=, -=, *= ke liye)
'''


# ============================================================
# 1. Arithmetic Operators
# ============================================================

# operator.add(a, b)       -> a + b
# operator.sub(a, b)       -> a - b
# operator.mul(a, b)       -> a * b
# operator.truediv(a, b)   -> a / b    (float result)
# operator.floordiv(a, b)  -> a // b   (floor division)
# operator.mod(a, b)       -> a % b
# operator.pow(a, b)       -> a ** b
# operator.neg(a)          -> -a
# operator.pos(a)          -> +a
# operator.abs(a)          -> abs(a)

import operator

print(operator.add(2, 3))         # Output: 5
print(operator.sub(10, 4))        # Output: 6
print(operator.mul(3, 4))         # Output: 12
print(operator.truediv(7, 2))     # Output: 3.5
print(operator.floordiv(7, 2))    # Output: 3
print(operator.mod(7, 3))         # Output: 1
print(operator.pow(2, 5))         # Output: 32
print(operator.neg(5))            # Output: -5
print(operator.abs(-7))           # Output: 7

# Strings aur lists pe bhi chalta hai (kyunki + aur * unpe chalte hain)
print(operator.add("Hello ", "World"))   # Output: Hello World
print(operator.add([1], [2]))            # Output: [1, 2]
print(operator.mul("ab", 3))             # Output: ababab


# ============================================================
# 2. Comparison Operators
# ============================================================

# operator.lt(a, b) -> a < b
# operator.le(a, b) -> a <= b
# operator.eq(a, b) -> a == b
# operator.ne(a, b) -> a != b
# operator.ge(a, b) -> a >= b
# operator.gt(a, b) -> a > b

import operator

print(operator.lt(1, 2))          # Output: True
print(operator.le(2, 2))          # Output: True
print(operator.eq("a", "a"))      # Output: True
print(operator.ne(1, 2))          # Output: True
print(operator.ge(1, 2))          # Output: False
print(operator.gt(5, 3))          # Output: True


# ============================================================
# 3. Logical Operators
# ============================================================

# operator.not_(a)      -> not a
# operator.truth(a)     -> bool(a)  (True/False)
# operator.is_(a, b)    -> a is b
# operator.is_not(a, b) -> a is not b
#
# Dhyan do: "and" aur "or" ka koi function nahi hai (kyunki wo short-circuit karte hain).
# Unke liye all() aur any() use karo.

import operator

print(operator.not_(0))           # Output: True
print(operator.truth([]))         # Output: False   (khaali list)
print(operator.truth([1]))        # Output: True

a = [1, 2]
b = [1, 2]
c = a
print(operator.is_(a, b))         # Output: False   (alag objects)
print(operator.is_(a, c))         # Output: True    (same object)
print(operator.is_not(a, b))      # Output: True

print(all([True, 1, "x"]))        # Output: True    ("and" ki jagah)
print(any([0, "", 5]))            # Output: True    ("or" ki jagah)


# ============================================================
# 4. Bitwise Operators
# ============================================================

# operator.and_(a, b)    -> a & b
# operator.or_(a, b)     -> a | b
# operator.xor(a, b)     -> a ^ b
# operator.invert(a)     -> ~a
# operator.lshift(a, n)  -> a << n
# operator.rshift(a, n)  -> a >> n
#
# Dhyan do: and_, or_, not_ ke naam me underscore hai (kyunki and, or, not Python keywords hain).

import operator

print(operator.and_(12, 10))      # Output: 8     (1100 & 1010 = 1000)
print(operator.or_(12, 10))       # Output: 14    (1100 | 1010 = 1110)
print(operator.xor(12, 10))       # Output: 6     (1100 ^ 1010 = 0110)
print(operator.invert(5))         # Output: -6    (~5 = -(5 + 1))
print(operator.lshift(1, 4))      # Output: 16    (1 << 4)
print(operator.rshift(16, 2))     # Output: 4     (16 >> 2)


# ============================================================
# 5. Sequence Operators
# ============================================================

# operator.concat(a, b)       -> a + b (sequences ke liye)
# operator.contains(a, b)     -> b in a        (DHYAN: argument ka order ulta hai)
# operator.countOf(a, b)      -> a me b kitni baar hai
# operator.indexOf(a, b)      -> a me b ka pehla index
# operator.getitem(a, i)      -> a[i]
# operator.setitem(a, i, v)   -> a[i] = v     (kuch return nahi karta)
# operator.delitem(a, i)      -> del a[i]     (kuch return nahi karta)

import operator

print(operator.concat([1, 2], [3]))             # Output: [1, 2, 3]
print(operator.contains([1, 2, 3], 2))          # Output: True    ( 2 in [1, 2, 3] )
print(operator.countOf([1, 2, 2, 3], 2))        # Output: 2
print(operator.indexOf([10, 20, 30], 20))       # Output: 1
print(operator.getitem([10, 20, 30], 1))        # Output: 20
print(operator.getitem("hello", slice(1, 3)))   # Output: el      (slicing bhi chalta hai)

lst = [10, 20, 30]
operator.setitem(lst, 0, 99)
print(lst)                                      # Output: [99, 20, 30]
operator.delitem(lst, 1)
print(lst)                                      # Output: [99, 30]


# ============================================================
# 6. itemgetter - Index / Key se Value Nikalna
# ============================================================

# operator.itemgetter(i)         -> ek callable banata hai jo obj[i] return kare
# operator.itemgetter(i, j, k)   -> multiple ho to TUPLE return karta hai
# List, tuple, dict, string sab pe chalta hai.
# Sabse zyada sorting me key= ke saath use hota hai.

import operator
from operator import itemgetter

print(itemgetter(1)([10, 20, 30]))                      # Output: 20
print(itemgetter(0, 2)([10, 20, 30]))                   # Output: (10, 30)     (multiple = tuple)
print(itemgetter("a", "b")({"a": 1, "b": 2, "c": 3}))   # Output: (1, 2)
print(itemgetter(0)("hello"))                           # Output: h

# Sorting: tuples ki list ko dusre element se sort karo
pairs = [(1, "b"), (3, "a"), (2, "c")]
print(sorted(pairs, key=itemgetter(1)))      # Output: [(3, 'a'), (1, 'b'), (2, 'c')]
print(sorted(pairs, key=lambda x: x[1]))     # Output: [(3, 'a'), (1, 'b'), (2, 'c')]  (same, lambda se)

# Multiple keys se sorting (pehle age, phir name)
people = [
    {"name": "Ravi", "age": 25},
    {"name": "Amit", "age": 22},
    {"name": "Neha", "age": 25},
]
result = sorted(people, key=itemgetter("age", "name"))
print([p["name"] for p in result])           # Output: ['Amit', 'Neha', 'Ravi']

# Descending
result = sorted(people, key=itemgetter("age"), reverse=True)
print([p["name"] for p in result])           # Output: ['Ravi', 'Neha', 'Amit']

# Dictionary ko value ke hisaab se sort karna
marks = {"Ravi": 80, "Amit": 95, "Neha": 70}
print(sorted(marks.items(), key=itemgetter(1)))
# Output: [('Neha', 70), ('Ravi', 80), ('Amit', 95)]

# min / max bhi key= leta hai
print(max(marks.items(), key=itemgetter(1)))   # Output: ('Amit', 95)
print(min(marks.items(), key=itemgetter(1)))   # Output: ('Neha', 70)

# map ke saath: matrix ka ek column nikalna
matrix = [[1, 2, 3], [4, 5, 6]]
print(list(map(itemgetter(1), matrix)))        # Output: [2, 5]


# ============================================================
# 7. attrgetter - Attribute Nikalna
# ============================================================

# operator.attrgetter("name")        -> obj.name
# operator.attrgetter("a", "b")      -> (obj.a, obj.b)
# operator.attrgetter("address.city")-> obj.address.city  (dotted name bhi chalta hai)
# Objects / classes ki list ko sort karne ke liye best.

import operator
from operator import attrgetter

class Address:
    def __init__(self, city):
        self.city = city

class Student:
    def __init__(self, name, marks, city):
        self.name = name
        self.marks = marks
        self.address = Address(city)

    def __repr__(self):
        return f"Student({self.name}, {self.marks})"

students = [Student("Ravi", 80, "Delhi"), Student("Amit", 95, "Pune"), Student("Neha", 80, "Agra")]

print(sorted(students, key=attrgetter("marks")))
# Output: [Student(Ravi, 80), Student(Neha, 80), Student(Amit, 95)]   (Ravi pehle, kyunki stable sort)

print(sorted(students, key=attrgetter("marks", "name")))
# Output: [Student(Neha, 80), Student(Ravi, 80), Student(Amit, 95)]

print(attrgetter("name", "marks")(students[0]))    # Output: ('Ravi', 80)
print(attrgetter("address.city")(students[0]))     # Output: Delhi

print(max(students, key=attrgetter("marks")))      # Output: Student(Amit, 95)


# ============================================================
# 8. methodcaller - Method Call Karna
# ============================================================

# operator.methodcaller("upper")           -> obj.upper()
# operator.methodcaller("split", ",")      -> obj.split(",")
# map / sorted ke saath string methods use karne ke liye.

import operator
from operator import methodcaller

print(methodcaller("upper")("hi"))                 # Output: HI
print(methodcaller("split", ",")("a,b,c"))         # Output: ['a', 'b', 'c']
print(methodcaller("replace", "a", "x")("banana")) # Output: bxnxnx

print(list(map(methodcaller("strip"), [" a ", "b ", " c"])))   # Output: ['a', 'b', 'c']

# Case-insensitive sorting
words = ["banana", "Apple", "cherry"]
print(sorted(words, key=methodcaller("lower")))    # Output: ['Apple', 'banana', 'cherry']
print(sorted(words, key=str.lower))                # Output: ['Apple', 'banana', 'cherry']  (simple case me yeh bhi)


# ============================================================
# 9. operator ke saath map(), reduce(), accumulate()
# ============================================================

import operator
from functools import reduce
from itertools import accumulate

# map: do lists ka elementwise operation
print(list(map(operator.add, [1, 2, 3], [10, 20, 30])))   # Output: [11, 22, 33]
print(list(map(operator.mul, [1, 2, 3], [4, 5, 6])))      # Output: [4, 10, 18]

# Dot product
print(sum(map(operator.mul, [1, 2, 3], [4, 5, 6])))       # Output: 32

# reduce: poori list ko ek value me badalna
print(reduce(operator.add, [1, 2, 3, 4]))                 # Output: 10
print(reduce(operator.mul, [1, 2, 3, 4]))                 # Output: 24   (factorial jaisa)

# accumulate: running (prefix) result
print(list(accumulate([1, 2, 3, 4], operator.mul)))       # Output: [1, 2, 6, 24]
print(list(accumulate([3, 1, 4, 1, 5], max)))             # Output: [3, 3, 4, 4, 5]   (running max)

# Do lists barabar hain ya nahi
a, b = [1, 2, 3], [1, 2, 3]
print(all(map(operator.eq, a, b)))                        # Output: True


# ============================================================
# 10. In-place Operators (+=, -=, *= ...)
# ============================================================

# operator.iadd(a, b)      -> a += b
# operator.isub(a, b)      -> a -= b
# operator.imul(a, b)      -> a *= b
# operator.iconcat(a, b)   -> a += b (sequences)
# Aur bhi: itruediv, ifloordiv, imod, ipow, iand, ior, ixor, ilshift, irshift
#
# Fark: Immutable (int, str, tuple) me NAYA object banta hai,
#       Mutable (list, dict, set) me ussi object ko badal deta hai.

import operator

x = 5
x = operator.iadd(x, 3)
print(x)                          # Output: 8     (naya int, x ko dobara assign karna padta hai)

lst = [1, 2]
same = lst
result = operator.iadd(lst, [3])
print(lst)                        # Output: [1, 2, 3]   (original list hi badli)
print(result is lst)              # Output: True        (naya object nahi banaya)
print(same)                       # Output: [1, 2, 3]   (same wale ko bhi dikhega)


# ============================================================
# 11. operator.index() aur length_hint()
# ============================================================

# operator.index(x)       -> x ko integer index me badalta hai (sirf integer-like objects ke liye)
# operator.length_hint(x) -> Length ka andaza (len na ho to default)

import operator

print(operator.index(5))                      # Output: 5
try:
    operator.index(5.0)
except TypeError as e:
    print("Error:", e)                        # Output: Error: 'float' object cannot be interpreted as an integer

print(operator.length_hint([1, 2, 3]))        # Output: 3
print(operator.length_hint(iter([1, 2]), 0))  # Output: 2


# ============================================================
# 12. Dunder Names (__add__ etc.)
# ============================================================

# Har function ka ek dunder version bhi hota hai (backward compatibility ke liye):
#   operator.add  ==  operator.__add__
# Naye code me normal naam (add) use karo.

import operator
print(operator.__add__(2, 3))       # Output: 5
print(operator.add is operator.__add__)   # Output: True


# ============================================================
# Operator Table (Symbol vs Function)
# ============================================================

#   a + b     operator.add(a, b)         a == b    operator.eq(a, b)
#   a - b     operator.sub(a, b)         a != b    operator.ne(a, b)
#   a * b     operator.mul(a, b)         a < b     operator.lt(a, b)
#   a / b     operator.truediv(a, b)     a <= b    operator.le(a, b)
#   a // b    operator.floordiv(a, b)    a > b     operator.gt(a, b)
#   a % b     operator.mod(a, b)         a >= b    operator.ge(a, b)
#   a ** b    operator.pow(a, b)         not a     operator.not_(a)
#   -a        operator.neg(a)            a is b    operator.is_(a, b)
#   a & b     operator.and_(a, b)        a | b     operator.or_(a, b)
#   a ^ b     operator.xor(a, b)         ~a        operator.invert(a)
#   a << b    operator.lshift(a, b)      a >> b    operator.rshift(a, b)
#   a[i]      operator.getitem(a, i)     b in a    operator.contains(a, b)
#   a @ b     operator.matmul(a, b)      a[i] = v  operator.setitem(a, i, v)


# ============================================================
# Common Errors
# ============================================================

import operator

# 1. and_ / or_ BITWISE hain, logical nahi
print(1 and 2)                      # Output: 2      (logical and)
print(operator.and_(1, 2))          # Output: 0      (bitwise: 01 & 10 = 00)

# 2. contains ka order ulta hai
print(2 in [1, 2, 3])                      # Output: True
print(operator.contains([1, 2, 3], 2))     # Output: True   (pehle container, phir item)

# 3. itemgetter me ek key to value, multiple keys to tuple
from operator import itemgetter
print(itemgetter(1)([10, 20, 30]))         # Output: 20      (value)
print(itemgetter(1, 2)([10, 20, 30]))      # Output: (20, 30)  (tuple)

# 4. itemgetter missing key / index pe error
try:
    itemgetter(5)([1, 2, 3])
except IndexError as e:
    print("Error:", e)                     # Output: Error: list index out of range

try:
    itemgetter("x")({"a": 1})
except KeyError as e:
    print("Error:", e)                     # Output: Error: 'x'

# 5. add me types ka mismatch
try:
    operator.add(1, "a")
except TypeError as e:
    print("Error:", e)                     # Output: Error: unsupported operand type(s) for +: 'int' and 'str'


# ============================================================
# DSA / INTERVIEW SECTION
# ============================================================

# ------------------------------------------------------------
# 1. Evaluate Reverse Polish Notation (Calculator Dispatch Table)
# ------------------------------------------------------------
# LeetCode: 150 Evaluate Reverse Polish Notation
# Operator symbol ko function se map karo, if-elif ki lambi chain nahi.
# Dhyan: "/" me zero ki taraf truncate karna hai, to int(truediv) use karo.

import operator

def eval_rpn(tokens):
    ops = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": lambda a, b: int(operator.truediv(a, b)),   # 6 / -132 = 0 (truncate)
    }
    stack = []
    for t in tokens:
        if t in ops:
            b = stack.pop()
            a = stack.pop()
            stack.append(ops[t](a, b))
        else:
            stack.append(int(t))
    return stack[-1]

print(eval_rpn(["2", "1", "+", "3", "*"]))                     # Output: 9
print(eval_rpn(["4", "13", "5", "/", "+"]))                    # Output: 6
print(eval_rpn(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]))   # Output: 22


# ------------------------------------------------------------
# 2. Merge Intervals (Sort by Start)
# ------------------------------------------------------------
# LeetCode: 56 Merge Intervals, 252 Meeting Rooms, 435 Non-overlapping Intervals

from operator import itemgetter

def merge(intervals):
    intervals.sort(key=itemgetter(0))              # start ke hisaab se sort
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged

print(merge([[1, 3], [8, 10], [2, 6], [15, 18]]))   # Output: [[1, 6], [8, 10], [15, 18]]


# ------------------------------------------------------------
# 3. Single Number / Missing Number (XOR with reduce)
# ------------------------------------------------------------
# LeetCode: 136 Single Number, 268 Missing Number
# XOR ki property: a ^ a = 0 aur a ^ 0 = a

import operator
from functools import reduce

print(reduce(operator.xor, [4, 1, 2, 1, 2]))       # Output: 4   (Single Number)

def missing_number(nums):
    n = len(nums)
    return reduce(operator.xor, range(n + 1)) ^ reduce(operator.xor, nums, 0)

print(missing_number([3, 0, 1]))                   # Output: 2


# ------------------------------------------------------------
# 4. Sort Characters by Frequency
# ------------------------------------------------------------
# LeetCode: 451 Sort Characters By Frequency

from collections import Counter
from operator import itemgetter

def frequency_sort(s):
    count = Counter(s)
    items = sorted(count.items(), key=itemgetter(1), reverse=True)
    return "".join(ch * freq for ch, freq in items)

print(frequency_sort("tree"))                      # Output: eetr   (e do baar, baaki ek ek)


# ------------------------------------------------------------
# 5. Top K Frequent Elements
# ------------------------------------------------------------
# LeetCode: 347 Top K Frequent Elements

import heapq
from collections import Counter
from operator import itemgetter

def top_k_frequent(nums, k):
    count = Counter(nums)
    top = heapq.nlargest(k, count.items(), key=itemgetter(1))   # O(n log k)
    return [num for num, _ in top]

print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))       # Output: [1, 2]

# sorted(...)[:k] bhi chalega, par O(n log n) hota hai. heapq.nlargest zyada efficient hai.


# ------------------------------------------------------------
# 6. Sort by Multiple Criteria (Mixed Ascending / Descending)
# ------------------------------------------------------------
# Sorting stable hoti hai, to do pass me sort kar sakte ho:
# pehle secondary key se, phir primary key se.
# itemgetter me minus nahi laga sakte, isliye ye trick kaam aati hai.

from operator import itemgetter

students = [("Ravi", 90), ("Amit", 85), ("Neha", 90), ("Zoya", 85)]

# Marks DESC, phir name ASC
s = sorted(students, key=itemgetter(0))            # pehle name (secondary)
s.sort(key=itemgetter(1), reverse=True)            # phir marks (primary), stable hai
print(s)
# Output: [('Neha', 90), ('Ravi', 90), ('Amit', 85), ('Zoya', 85)]

# Lambda se ek hi pass me
print(sorted(students, key=lambda x: (-x[1], x[0])))
# Output: [('Neha', 90), ('Ravi', 90), ('Amit', 85), ('Zoya', 85)]


# ------------------------------------------------------------
# 7. Product of Array Except Self (accumulate + mul)
# ------------------------------------------------------------
# LeetCode: 238 Product of Array Except Self
# Left prefix products aur right prefix products ko multiply karo.

import operator
from itertools import accumulate

def product_except_self(nums):
    left = list(accumulate(nums, operator.mul, initial=1))[:-1]
    right = list(accumulate(reversed(nums), operator.mul, initial=1))[:-1][::-1]
    return list(map(operator.mul, left, right))

print(product_except_self([1, 2, 3, 4]))           # Output: [24, 12, 8, 6]


# ------------------------------------------------------------
# 8. Trapping Rain Water (accumulate + max)
# ------------------------------------------------------------
# LeetCode: 42 Trapping Rain Water
# Har jagah ka left_max aur right_max nikalo, paani = min(left, right) - height

from itertools import accumulate

def trap(height):
    left_max = list(accumulate(height, max))
    right_max = list(accumulate(reversed(height), max))[::-1]
    return sum(min(l, r) - h for l, r, h in zip(left_max, right_max, height))

print(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))  # Output: 6


# ------------------------------------------------------------
# 9. Group By Key (itemgetter + groupby)
# ------------------------------------------------------------
# groupby ke liye data pehle usi key se SORT hona chahiye.

from itertools import groupby
from operator import itemgetter

data = [("a", 1), ("b", 2), ("a", 3), ("b", 4)]
data.sort(key=itemgetter(0))
grouped = {k: [v for _, v in g] for k, g in groupby(data, key=itemgetter(0))}
print(grouped)                                      # Output: {'a': [1, 3], 'b': [2, 4]}


# ------------------------------------------------------------
# 10. K Closest Points / Sort Objects by Attribute
# ------------------------------------------------------------
# LeetCode: 973 K Closest Points to Origin

import heapq
from operator import itemgetter

points = [[1, 3], [-2, 2], [5, 8]]
dist = [(x * x + y * y, [x, y]) for x, y in points]
closest = heapq.nsmallest(2, dist, key=itemgetter(0))
print([p for _, p in closest])                      # Output: [[-2, 2], [1, 3]]


# ============================================================
# lambda vs operator (kab kya?)
# ============================================================

# operator.itemgetter(1)   -> simple index / key nikalna (chhota, fast, picklable)
# operator.attrgetter("x") -> simple attribute
# operator.add / mul       -> reduce, map, accumulate me
# lambda                   -> jab koi calculation / condition ho
#                             (jaise lambda x: (-x[1], x[0]), lambda x: x[1] % 2)
#
# Time Complexity: Har operator function ka call O(1) hota hai
# (jo operation karta hai, jaise list concat O(n), uski cost alag hai).

'''
# ============================================================
# Quick Comparison
# ============================================================

  itemgetter(1)        -> obj[1]            (list, tuple, dict, str)
  itemgetter(0, 2)     -> (obj[0], obj[2])  (multiple = tuple)
  attrgetter("x")      -> obj.x
  attrgetter("a.b")    -> obj.a.b
  methodcaller("f", 1) -> obj.f(1)

  operator.add        -> lambda a, b: a + b
  operator.mul        -> lambda a, b: a * b
  operator.eq         -> lambda a, b: a == b

  and / or            -> function nahi hai, all() / any() use karo
  and_ / or_          -> BITWISE (&, |), logical nahi
  truediv             -> / (float),   floordiv -> // (floor)
  contains(a, b)      -> b in a   (order ulta)

  iadd (list)         -> Wahi list badalta hai (mutable)
  iadd (int / str)    -> Naya object return karta hai (immutable)

# ============================================================
# Most Important operator Use-Cases
# ============================================================

                        operator
                           |
        +------------------+-------------------+
        |                  |                   |
   itemgetter/         add/mul/xor         methodcaller
   attrgetter          (with reduce,           |
        |               map, accumulate)   str methods
   Sorting / min / max       |             in map/sorted
   List of tuples /      Prefix product
   dicts / objects       XOR tricks
   Merge Intervals       Dispatch table (RPN)

# ============================================================
# Quick Revision
# ============================================================

  add, sub, mul, truediv, floordiv, mod, pow -> Arithmetic
  lt, le, eq, ne, ge, gt                     -> Comparison
  not_, truth, is_, is_not                   -> Logical / identity
  and_, or_, xor, invert, lshift, rshift     -> Bitwise
  getitem, setitem, contains, countOf        -> Sequence
  itemgetter / attrgetter / methodcaller     -> Sorting ke hero
  iadd, imul ...                             -> In-place (+=, *=)

# ============================================================
# Interview Golden Rules
# ============================================================

  1. Sorting ke key me simple index / attribute ho to itemgetter / attrgetter use karo
  2. reduce / accumulate ke saath lambda ki jagah operator.add / mul / xor use karo
  3. Calculator / RPN me operator ko dict me map karo (dispatch table)
  4. Single Number / Missing Number -> reduce(operator.xor, ...)
  5. Mixed ascending / descending sort -> do pass (stable sort) ya lambda (-x, y)
  6. Top K -> heapq.nlargest(k, items, key=itemgetter(1))
  7. groupby se pehle data usi key pe sort karo
  8. "/" me truncate chahiye (RPN) to int(operator.truediv(a, b)) use karo
  9. Do lists elementwise compare -> all(map(operator.eq, a, b))
  10. Complex logic (calculation / condition) ho to lambda behtar hai

# ============================================================
# Common Mistakes
# ============================================================

  operator.and_(1, 2)      -> 0 aata hai (bitwise), 1 and 2 = 2 (logical)
  operator.contains(2, [..]) -> Galat order, pehle container do
  itemgetter(1, 2)         -> Tuple return karta hai, value nahi
  itemgetter(5)(lst)       -> IndexError agar index nahi hai
  itemgetter("x")(d)       -> KeyError agar key nahi hai
  setitem / delitem        -> None return karte hain
  iadd(int, 1)             -> Return value ko assign karna zaruri hai
  operator.add(1, "a")     -> TypeError
  operator.index(5.0)      -> TypeError (float integer index nahi)
  key=itemgetter(1)(x)     -> Galat, key me function pass karo, use call mat karo

# ============================================================
# Easy Memory Trick
# ============================================================

  itemgetter    -> "ITEM = [ ]  (index / key se nikalo)"
  attrgetter    -> "ATTRIBUTE = .  (dot se nikalo)"
  methodcaller  -> "METHOD = ()  (call karo)"
  add / mul     -> "OPERATOR ko FUNCTION banao, map / reduce me daalo"
  xor           -> "Same wale cancel ho jate hain (a ^ a = 0)"
  not_ / and_ / or_ -> "Underscore isliye, kyunki not / and / or keywords hain"

'''
