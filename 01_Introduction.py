# Introduction to Python

# Python is a very popular general-purpose programming language.
# It was created by Guido van Rossum during 1985- 1990. 
# Python source code is also available under the GNU General Public License (GPL).

# Python Features 👍
# │
# ├── Open Source        →  Free hai, code open hai, koi bhi use/modify kar sakta hai
# ├── Cross Platform     →  Same code Windows, Linux, macOS sab par chalta hai
# ├── Interpreted        →  Line-by-line run hota hai, alag se compile nahi karna padta
# ├── Interactive        →  Terminal me code likho aur turant result dekho
# ├── Case Sensitive     →  name, Name, NAME teeno alag variables hain
# ├── Object Oriented    →  Class aur object bana sakte hain (sab kuch object hai)
# ├── Multi-Paradigm     →  OOP,procedural aur functional 3no style me code likh sakte
# ├── High Level         →  English jaisi simple syntax, memory ki tension nahi
# ├── Dynamically Typed  →  Type batana nahi padta, value se decide hota hai (x = 5)
# ├── Strongly Typed     →  Alag types automatically mix nahi hote ("5" + 5 → TypeError)
# ├── Indentation Based  →  { } ki jagah spaces/indentation se code block banta hai
# ├── Batteries Included →  Bahut badi standard library (math, os, json, re...) built-in
# ├── Huge Ecosystem     →  pip se lakhon packages (NumPy, Pandas, Django, PyTorch)
# ├── Extensible         →  C/C++ code ke saath jod sakte hain 
# └── Garbage Collected  →  Unused memory Python khud free kar deta hai



print("Hello Python, Lets start building AI Agents")   # Hello Python, Lets start building AI Agents

# 1. Python input() Function 👍
# input()       → Take input from the user as a string
# input(prompt) → Display prompt and take input from the user

name:str = input("Enter your name: ")
print(name)                 # jo naam type kiya, e.g. Ankit

age:int = int(input("Enter your age: "))
print(age)                  # e.g. 26  (int me convert hokar)

price:float = float(input("Enter price: "))
print(price)                # e.g. 99.5  (float me convert hokar)


# Walrus Operator (:=)
# := → Assign a value to a variable inside an expression

if (x := 10) > 5:
    print(x)                # 10

if (name := input("Enter your name: ")):
    print("Hello", name)    # e.g. Hello Ankit  (agar naam khali nahi hai)

while (name := input("Enter name: ")) != "exit":
    print("Hello", name)    # Hello <name> ... jab tak "exit" type na karo


# 2. Comments 👍
# Single Line Comment → #
# Multi Line Comment  → ''' '''



# 3. Variables 👍
# Variable = Named place/reference for a value 📦➡️💾
# Dont use any special character except _ (undescore)
# Not use space between variable 
# We can Write varibale in different ways
#   a. Pascal Case 
#   b. Camel Case 
#   c. Snake Case

name:str = "Ankit Singh"
age:int = 26
admin:bool = True | False 


# Python String Formatting 
# ├── f-string        → Insert variables/expressions directly into a string
# ├── format()        → Insert values using {} placeholders
# ├── % formatting    → Old-style string formatting
# └── Template String → Format string using Template class

# f-string
name = "Ankit"
age = 20
print(f"My name is {name} and I am {age} years old.")   

# str.format()
name = "Ankit"
age = 20
print("My name is {} and I am {} years old.".format(name, age))
print("Name: {0}, Age: {1}".format("Rahul", 20))
print("Name: {name}, Age: {age}".format(name="Rahul", age=20))

# % Formatting
name = "Rahul"
age = 20
print("My name is %s and I am %d years old." % (name, age))



# 4. Python Data Types 👍
#    ├── Numeric  → int, float, complex
#    ├── Sequence → str, list, tuple, range
#    ├── Mapping  → dict
#    ├── Set      → set, frozenset
#    ├── Boolean  → bool (True | False)
#    ├── Binary   → bytes, bytearray, memoryview
#    └── None     → NoneType

# Note : type() - Used to check the data type

name : str = "Ankit Singh"
print(name , type(name))    # Ankit Singh <class 'str'>


# 5. Python Type Conversion 👍

# Implicit Type Conversion → Python automatically converts the data type
# Explicit Type Conversion → Programmer manually converts the data type

# int(value)          → Convert value into integer
# float(value)        → Convert value into floating-point number
# str(value)          → Convert value into string
# bool(value)         → Convert value into Boolean (True/False)
# complex(value)      → Convert value into complex number
# list(iterable)      → Convert iterable into list
# tuple(iterable)     → Convert iterable into tuple
# set(iterable)       → Convert iterable into set
# dict(iterable)      → Convert iterable into dictionary
# frozenset(iterable) → Convert iterable into frozen set
# bytes(source)       → Convert source into bytes
# bytearray(source)   → Convert source into mutable bytearray
# ord(char)           → Convert character into Unicode number
# chr(number)         → Convert Unicode number into character

# int(value)          → Convert value into integer
print(int("10"))            # 10
print(int(3.9))             # 3   (decimal hissa kat jata hai, round nahi hota)
print(int("1010", 2))       # 10  (binary string → integer)

# float(value)        → Convert value into floating-point number
print(float("3.14"))        # 3.14
print(float(5))             # 5.0

# str(value)          → Convert value into string
print(str(100))             # '100'
print(str([1, 2, 3]))       # '[1, 2, 3]'

# bool(value)         → Convert value into Boolean (True/False)
print(bool(1))              # True
print(bool("hello"))        # True
print(bool(0))              # False
print(bool(""))             # False  (empty string)
print(bool([]))             # False  (empty list)

# complex(value)      → Convert value into complex number
print(complex(2, 3))        # (2+3j)
print(complex("1+2j"))      # (1+2j)

# list(iterable)      → Convert iterable into list
print(list("abc"))          # ['a', 'b', 'c']
print(list((1, 2, 3)))      # [1, 2, 3]

# tuple(iterable)     → Convert iterable into tuple
print(tuple([1, 2, 3]))     # (1, 2, 3)
print(tuple("hi"))          # ('h', 'i')

# set(iterable)       → Convert iterable into set
print(set([1, 2, 2, 3]))    # {1, 2, 3}  (duplicates hat jate hain)
print(set("hello"))         # {'h', 'e', 'l', 'o'}  (order fixed nahi)

# dict(iterable)      → Convert iterable into dictionary
print(dict([("a", 1), ("b", 2)]))   # {'a': 1, 'b': 2}  (pairs ki list chahiye)
print(dict(name="Rahul", age=20))   # {'name': 'Rahul', 'age': 20}

# frozenset(iterable) → Convert iterable into frozen set
fs = frozenset([1, 2, 2, 3])
print(fs)                   # frozenset({1, 2, 3})
# fs.add(4)                 # ❌ Error → frozenset immutable hota hai

# bytes(source)       → Convert source into bytes
print(bytes("hi", "utf-8")) # b'hi'
print(bytes([65, 66, 67]))  # b'ABC'
print(bytes(3))             # b'\x00\x00\x00'  (3 zero bytes)

# bytearray(source)   → Convert source into mutable bytearray
ba = bytearray("hi", "utf-8")
print(ba)                   # bytearray(b'hi')
ba[0] = 72                  # change kar sakte ho (mutable)
print(ba)                   # bytearray(b'Hi')

# ord(char)           → Convert character into Unicode number
print(ord("A"))             # 65
print(ord("a"))             # 97

# chr(number)         → Convert Unicode number into character
print(chr(65))              # 'A'
print(chr(97))              # 'a'



# 6. Python Falsy Values 👍

# False → Boolean False
# None → No value / Null value
# 0 → Integer zero
# 0.0 → Float zero
# 0j → Complex zero
# "" → Empty string
# [] → Empty list
# () → Empty tuple
# {} → Empty dictionary
# set() → Empty set
# range(0) → Empty range

print(bool(0))          # False
print(bool(False))      # False
print(bool(0.0))        # False
print(bool(0j))         # False
print(bool(""))         # False
print(bool([]))         # False
print(bool(()))         # False
print(bool({}))         # False
print(bool(set()))      # False
print(bool(range(0)))   # False


# 7. Python Operators 👍
#    │
#    ├── Arithmetic →  +, -, *, /, //, %, **
#    ├── Assignment →  =, +=, -=, *=, /=, //=, %=, **=, &=, |=, ^=, >>=, <<=
#    ├── Comparison →  ==, !=, >, <, >=, <=
#    ├── Logical    →  and, or, not
#    ├── Bitwise    →  &, |, ^, ~, <<, >>
#    ├── Membership →  in, not in
#    ├── Identity   →  is, is not
#    └── Walrus     →  :=

# Membership Operators (in, not in)
# in     → True agar value sequence/collection me present hai
# not in → True agar value sequence/collection me present NAHI hai

fruits = ["apple", "banana", "mango"]
print("apple" in fruits)         # True
print("grapes" in fruits)        # False
print("grapes" not in fruits)    # True

print("Py" in "Python")          # True  (string me substring check)
print(3 in (1, 2, 3))            # True  (tuple)
print(5 in {1, 2, 3})            # False (set)

student = {"name": "Ankit", "age": 22}
print("name" in student)         # True  (dictionary me KEY check hoti hai)
print("Ankit" in student)        # False (value check nahi hoti)
print("Ankit" in student.values())  # True (value check ke liye .values())

# Identity Operators (is, is not)
# is     → True agar dono variables SAME object (same memory) ko point karte hain
# is not → True agar dono variables DIFFERENT objects ko point karte hain
# Note: == value compare karta hai, is memory/identity compare karta hai

a = [1, 2, 3]
b = a            # b same list ko point karta hai
c = [1, 2, 3]    # c ek nayi list hai (same value, alag object)

print(a == c)    # True  (values same hain)
print(a is c)    # False (alag objects hain)
print(a is b)    # True  (same object)
print(a is not c)  # True

print(id(a), id(b), id(c))  # e.g. 2696876849344 2696876849344 2696876849472
                            # (a aur b ka id same, c ka alag; number har run me badalta hai)

x = None
print(x is None)      # True  (None check ke liye hamesha 'is' use karo)
print(x is not None)  # False

# Walrus Operator (:=)  → Python 3.8+
# := → Expression ke andar hi variable ko value assign karta hai

# Without walrus
nums = [10, 20, 30, 40]
n = len(nums)
if n > 3:
    print(f"List is long ({n} elements)")    # List is long (4 elements)

# With walrus
if (n := len(nums)) > 3:
    print(f"List is long ({n} elements)")    # List is long (4 elements)

# List comprehension me walrus → calculation ek hi baar hoti hai
values = [1, 2, 3, 4, 5]
squares = [y for v in values if (y := v * v) > 5]
print(squares)    # [9, 16, 25]

# While loop me walrus
data = [5, 8, 2]
while (item := data.pop()) != 5:
    print(item)   # 2, 8  (5 milte hi loop ruk jata hai)


# 8. Python Conditional Statements & Loops👍

# ├── if           → Execute block when condition is True
# ├── if-else      → Execute one block if True, another if False
# ├── if-elif      → Check multiple conditions
# ├── if-elif-else → Check multiple conditions with default else block
# ├── for Loop     → Iterate over a sequence/iterable
# └── while Loop   → Repeat while condition is True

# Nested IF
age = 20
citizen = True
if age >= 18:
    if citizen:
        print("Eligible")       # Eligible

# Nested loop
for i in range(3):
    for j in range(3):
        print(i, j)
# Output (har pair nayi line me):
# 0 0, 0 1, 0 2, 1 0, 1 1, 1 2, 2 0, 2 1, 2 2

# While
i = 1
while i <= 5:
    print(i)
    i += 1
# Output: 1, 2, 3, 4, 5   (har value nayi line me)


# Python Loop Control Statements
# ├── break       → Stop the loop immediately
# ├── continue    → Skip current iteration and continue loop
# └── pass        → Do nothing; used as a placeholder

# break
for i in range(10):
    if i == 5:
        break
    print(i)    # Output: 0, 1, 2, 3, 4   (5 aate hi loop band)

# continue
for i in range(5):
    if i == 2:
        continue
    print(i)    # Output: 0, 1, 3, 4   (2 skip ho gaya)

# pass
for i in range(5):
    if i == 2:
        pass
    print(i)
# Output: 0, 1, 2, 3, 4   (pass kuch nahi karta, 2 bhi print hota hai)


# Python for Loop 
# ├── for with range()       → Repeat loop for a specific number of times
# ├── for with string        → Iterate through characters
# ├── for with list/tuple    → Iterate through elements
# ├── for with set           → Iterate through set elements
# ├── for with dictionary    → Iterate through dictionary
# ├── for with enumerate()   → Iterate with index + value
# ├── for with zip()         → Iterate over multiple iterables together
# └── nested for             → for loop inside another for loop

# Range = range(start,stop,step)
# Note  = Default value ( start = 0, stop = Infinite, step = 1 )
for i in range(5):
    print(i)    # Output: 0, 1, 2, 3, 4

for i in range(5, 11):
    print(i)    # Output: 5, 6, 7, 8, 9, 10   (11 include nahi hota)

for i in range(5, 11, 2):
    print(i)    # Output: 5, 7, 9   (step 2)

for i in range(10, 0, -1):
    print(i)    # Output: 10, 9, 8, 7, 6, 5, 4, 3, 2, 1   (ulta, 0 include nahi)

# String 
for ch in "Python":
    print(ch)   # Output: P, y, t, h, o, n   (har character nayi line me)

# List 
for item in [10, 20, 30]:
    print(item) # Output: 10, 20, 30

# Dict 
data = {"name": "Rahul", "age": 20}
for key in data:
    print(key)  # Output: name, age   (dict par loop sirf KEYS deta hai)

# enumerate()
names = ["A", "B", "C"]
for index, name in enumerate(names):
    print(index, name)  # Output: 0 A, 1 B, 2 C

# zip()
names = ["A", "B"]
ages = [20, 25]
for name, age in zip(names, ages):
    print(name, age)    # Output: A 20, B 25

# Find Prime Number between 1 - 100
def checkPrime(value: int):
    count: int = 0
    for i in range(1, value + 1):
        if value % i == 0:
            count = count + 1
    return count == 2
for i in range(1, 101):
    if(checkPrime(i)):
        print(i)
# Output: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
#         53, 59, 61, 67, 71, 73, 79, 83, 89, 97   (total 25 primes, har ek nayi line me)

