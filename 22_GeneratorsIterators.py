# Python Generators & Iterators (Deep Dive)

# Ye topic Python ke sabse IMPORTANT core concepts me se ek hai.
# itertools, functools, aur async programming - sab isi concept
# ke upar based hain. Isliye ise bahut deeply samajhna zaroori hai.


# ============================================================
# PART 1: ITERABLE vs ITERATOR (Basic Difference)
# ============================================================

# ITERABLE
# --------
# Koi bhi object jispe hum "for loop" chala sakte hain, wo Iterable hai.
# Example: list, tuple, string, dict, set
# Ek Iterable object me __iter__() method hona chahiye.

numbers = [1, 2, 3]   # Ye ek Iterable hai
for n in numbers:
    print(n)
# Output: 1 2 3


# ITERATOR
# --------
# Iterator wo object hai jo:
# 1. __iter__() method rakhta hai (khud ko return karta hai)
# 2. __next__() method rakhta hai (next value deta hai)
# Iterator "state" yaad rakhta hai - ki last kaha tak gaya tha.

# Kaise pata chalega ki kuch Iterable hai ya Iterator?
numbers = [1, 2, 3]
print(hasattr(numbers, "__iter__"))   # Output: True  (Iterable hai)
print(hasattr(numbers, "__next__"))   # Output: False (Iterator NAHI hai)

iterator = iter(numbers)
print(hasattr(iterator, "__iter__"))  # Output: True
print(hasattr(iterator, "__next__"))  # Output: True  (Ab Iterator ban gaya)


# ============================================================
# PART 2: iter() aur next() functions
# ============================================================

# iter(iterable)  -> Iterable se ek Iterator object banata hai
# next(iterator)  -> Iterator se next value nikalta hai

numbers = [10, 20, 30]
it = iter(numbers)

print(next(it))   # Output: 10
print(next(it))   # Output: 20
print(next(it))   # Output: 30
print(next(it))   # Raises: StopIteration (kyunki ab koi element nahi bacha)


# StopIteration Error ko handle karna

numbers = [10, 20]
it = iter(numbers)

while True:
    try:
        value = next(it)
        print(value)
    except StopIteration:
        print("Iteration khatam ho gayi")
        break

# Output:
# 10
# 20
# Iteration khatam ho gayi


# NOTE: For loop internally yahi karta hai:
# 1. iter(numbers) call karke iterator banata hai
# 2. Baar baar next() call karta hai
# 3. StopIteration aane pe loop khud ruk jata hai


# ============================================================
# PART 3: Custom Iterator Class Banana
# ============================================================

# Apna khud ka Iterator banane ke liye class me
# __iter__() aur __next__() dono define karne padte hain.

class CountUpTo:
    def __init__(self, limit):
        self.limit = limit
        self.current = 1

    def __iter__(self):
        return self          # khud ko return karta hai

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration
        value = self.current
        self.current += 1
        return value

counter = CountUpTo(5)
for num in counter:
    print(num, end=" ")

# Output: 1 2 3 4 5


# Custom Iterator Example 2: Even Numbers Generator (manually)

class EvenNumbers:
    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration
        value = self.current
        self.current += 2
        return value

evens = EvenNumbers(10)
print(list(evens))   # Output: [0, 2, 4, 6, 8, 10]


# Problem with Custom Iterators:
# - Bahut zyada code likhna padta hai (boilerplate)
# - State manually manage karni padti hai
# - Isi problem ko SOLVE karta hai -> GENERATORS


# ============================================================
# PART 4: GENERATORS (The Easy Way to Make Iterators)
# ============================================================

# Generator ek special type ka function hai jo "yield" keyword use karta hai.
# Normal function "return" karke turant khatam ho jata hai.
# Generator function "yield" karke PAUSE ho jata hai,
# aur agli baar wahi se resume hota hai jaha se ruka tha.
#
# Generator automatically Iterator ban jata hai -
# hume __iter__ aur __next__ khud se likhne ki zaroorat nahi padti.


# Simple Generator Example

def count_up_to(limit):
    current = 1
    while current <= limit:
        yield current      # yahan pause hota hai
        current += 1       # agli call pe yahin se resume hoga

gen = count_up_to(5)
print(gen)   # Output: <generator object count_up_to at 0x...>

print(next(gen))   # Output: 1
print(next(gen))   # Output: 2
print(next(gen))   # Output: 3

# Ya phir for loop se seedha use kar sakte hain
for num in count_up_to(5):
    print(num, end=" ")

# Output: 1 2 3 4 5


# Yahi upar wala CountUpTo class, generator se sirf 4 lines me:

def count_up_to_v2(limit):
    current = 1
    while current <= limit:
        yield current
        current += 1

# Dekho kitna chhota ho gaya compared to class-based iterator!


# ============================================================
# PART 5: yield vs return - IMPORTANT DIFFERENCE
# ============================================================

# return -> Function turant khatam ho jata hai, ek value deta hai
# yield  -> Function PAUSE hota hai, value deta hai, state SAVE rehti hai

def normal_function():
    return 1
    return 2   # Ye kabhi execute nahi hoga (unreachable code)

def generator_function():
    yield 1
    yield 2
    yield 3

gen = generator_function()
print(next(gen))   # Output: 1
print(next(gen))   # Output: 2
print(next(gen))   # Output: 3
print(next(gen))   # Raises: StopIteration


# ============================================================
# PART 6: Generator ki State kaise maintain hoti hai (Deep Understanding)
# ============================================================

def demo_generator():
    print("Step 1 start")
    yield 1
    print("Step 2 start")
    yield 2
    print("Step 3 start")
    yield 3
    print("Generator khatam")

gen = demo_generator()

print("Pehla next() call:")
print(next(gen))
# Output:
# Pehla next() call:
# Step 1 start
# 1

print("\nDoosra next() call:")
print(next(gen))
# Output:
# Doosra next() call:
# Step 2 start
# 2

print("\nTeesra next() call:")
print(next(gen))
# Output:
# Teesra next() call:
# Step 3 start
# 3

# Important: "Step 1 start" pehle next() pe print hua,
# function call karte waqt NAHI. Generator function call karne se
# code turant execute NAHI hota - sirf generator object banta hai.


# ============================================================
# PART 7: Generator Expression (List Comprehension jaisa, but lazy)
# ============================================================

# List comprehension -> [] use karte hain, PURI list turant memory me banti hai
# Generator expression -> () use karte hain, values LAZILY generate hoti hain

# List Comprehension
squares_list = [x * x for x in range(5)]
print(squares_list)   # Output: [0, 1, 4, 9, 16]  (poori list memory me hai)

# Generator Expression
squares_gen = (x * x for x in range(5))
print(squares_gen)    # Output: <generator object <genexpr> at 0x...>
print(list(squares_gen))   # Output: [0, 1, 4, 9, 16]

# Important: Generator ek baar use hone ke baad KHATAM ho jata hai
squares_gen = (x * x for x in range(3))
print(list(squares_gen))   # Output: [0, 1, 4]
print(list(squares_gen))   # Output: [] (khali, kyunki already consume ho chuka)


# ============================================================
# PART 8: Why Use Generators? (Memory Efficiency - BAHUT IMPORTANT)
# ============================================================

# List: Saari values ek sath memory me store hoti hain
# Generator: Values ek-ek karke generate hoti hain (on-demand),
#            isliye memory bahut kam lagti hai

import sys

# List with 1 million numbers
big_list = [x for x in range(1000000)]
print(sys.getsizeof(big_list))   # Output: ~8448728 bytes (bahut zyada memory)

# Generator with 1 million numbers
big_gen = (x for x in range(1000000))
print(sys.getsizeof(big_gen))    # Output: ~200 bytes (bahut kam memory)

# Real Use Case: Bade files read karna, database se lakhon records
# process karna, infinite sequences banana - sab jagah generator best hai.


# ============================================================
# PART 9: yield from (Delegating to another Generator)
# ============================================================

# "yield from" ek generator ke andar se doosre iterable/generator ke
# saare values yield karne ka shortcut hai.

def inner_generator():
    yield 1
    yield 2
    yield 3

def outer_generator():
    yield "start"
    yield from inner_generator()   # inner ke saare values yield karega
    yield "end"

for value in outer_generator():
    print(value, end=" ")

# Output: start 1 2 3 end


# yield from Example: Nested Lists Flatten karna

def flatten(nested_list):
    for item in nested_list:
        if isinstance(item, list):
            yield from flatten(item)   # recursive delegation
        else:
            yield item

data = [1, [2, 3, [4, 5]], 6, [7, [8, 9]]]
print(list(flatten(data)))
# Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]


# ============================================================
# PART 10: send() - Generator ko Value BHEJNA (Two-way communication)
# ============================================================

# send() se hum generator ke andar value bhej sakte hain,
# jo "yield" expression ki jagah use hoti hai.

def echo_generator():
    while True:
        received = yield
        print("Received:", received)

gen = echo_generator()
next(gen)              # generator ko "yield" tak pahunchana zaroori hai (priming)
gen.send("Hello")      # Output: Received: Hello
gen.send("World")      # Output: Received: World


# send() Example: Running Total Generator

def running_total():
    total = 0
    while True:
        value = yield total
        total += value

gen = running_total()
next(gen)              # priming - generator ko start karna
print(gen.send(10))    # Output: 10
print(gen.send(20))    # Output: 30
print(gen.send(5))     # Output: 35


# ============================================================
# PART 11: throw() and close() - Generator Control Methods
# ============================================================

# throw() -> Generator ke andar exception bhej sakte hain
# close()  -> Generator ko permanently band kar sakte hain

def controlled_generator():
    try:
        while True:
            yield "running"
    except ValueError:
        print("ValueError handle hua generator ke andar")
    finally:
        print("Generator band ho raha hai")

gen = controlled_generator()
print(next(gen))         # Output: running

gen.throw(ValueError)    
# Output: ValueError handle hua generator ke andar
#         Generator band ho raha hai

# close() example
gen2 = controlled_generator()
print(next(gen2))    # Output: running
gen2.close()          # Output: Generator band ho raha hai


# ============================================================
# PART 12: Generator vs Normal Function vs List - Comparison
# ============================================================

# Normal Function:
#   -> Puri value ek baar me return karta hai
#   -> Memory: Poori data ek sath store hoti hai

# List:
#   -> Saara data pehle se memory me store hota hai
#   -> Indexing, slicing, len() sab kaam karte hain
#   -> Multiple baar iterate kar sakte hain

# Generator:
#   -> Data ek-ek karke (lazy) generate hota hai
#   -> Memory efficient hai (bade data ke liye best)
#   -> Sirf EK BAAR iterate kar sakte hain
#   -> Indexing/slicing/len() NAHI kaam karte


# ============================================================
# Real DSA Example 1: Fibonacci Generator (Infinite)
# ============================================================

def fibonacci_generator():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = fibonacci_generator()
result = [next(fib) for _ in range(10)]
print(result)
# Output: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


# ============================================================
# Real DSA Example 2: Reading Large File Line by Line (Memory Efficient)
# ============================================================

def read_large_file(file_path):
    with open(file_path, "r") as file:
        for line in file:
            yield line.strip()

# Usage (agar file exist karti):
# for line in read_large_file("bigfile.txt"):
#     process(line)
#
# Ye approach poori file ko memory me load NAHI karta,
# ek-ek line karke process karta hai - GB size files ke liye perfect.


# ============================================================
# Real DSA Example 3: Prime Number Generator
# ============================================================

def prime_generator():
    num = 2
    while True:
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
        num += 1

primes = prime_generator()
first_10_primes = [next(primes) for _ in range(10)]
print(first_10_primes)
# Output: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


# ============================================================
# Quick Comparison
# ============================================================

# Iterable        -> Jispe loop chal sake (__iter__ hona chahiye)
# Iterator        -> __iter__ + __next__ dono ho, state yaad rakhe
# Generator       -> yield use karke automatically Iterator banane ka easy tarika
# Generator Expr  -> () syntax, list comprehension jaisa but lazy
# yield from      -> Ek generator se doosre generator ko delegate karna
# send()          -> Generator ke andar value bhejna
# throw()/close() -> Generator ko control karna (exception/stop)


# ============================================================
# Most Important Concepts for Interviews
# ============================================================

#              Iterators & Generators
#                       |
#        +--------------+---------------+
#        |              |               |
#   Custom Iterator   Generator        Memory
#   (class based)     (yield based)    Efficiency
#        |              |               |
#   __iter__/__next__  Lazy Eval    Big Data/Files
#                       Infinite Seq  Streaming


# ============================================================
# Quick Revision
# ============================================================

# Iterable
#     -> Loop chalane layak object (list, tuple, string, etc.)
#
# Iterator
#     -> __iter__ aur __next__ wala object, state yaad rakhta hai
#
# Generator
#     -> yield use karne wala function, automatically Iterator hota hai
#
# Generator Expression
#     -> () wala comprehension, lazy evaluation
#
# yield from
#     -> Doosre generator/iterable ko delegate karna
#
# send() / throw() / close()
#     -> Generator ko control karne ke advanced methods


# ============================================================
# Easy Memory Trick
# ============================================================

# Iterable    -> "CAN BE LOOPED"
# Iterator    -> "REMEMBERS POSITION"
# Generator   -> "PAUSE AND RESUME (yield)"
# yield from  -> "DELEGATE TO ANOTHER"
# send()      -> "TWO-WAY COMMUNICATION"
