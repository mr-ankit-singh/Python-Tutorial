print("Hello Python, Lets start building AI Agents")

# 1. Python input() Function 👍
# input() → Take input from the user as a string
# input(prompt) → Display prompt and take input from the user

name:str = input("Enter your name: ")
print(name)

age:int = int(input("Enter your age: "))
print(age)

price:float = float(input("Enter price: "))
print(price)

# Walrus Operator (:=)
# := → Assign a value to a variable inside an expression

if (x := 10) > 5:
    print(x)

if (name := input("Enter your name: ")):
    print("Hello", name)

while (name := input("Enter name: ")) != "exit":
    print("Hello", name)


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
print("Name: {0}, Age: {1}".format("Rahul", 20))                # Index ke saath
print("Name: {name}, Age: {age}".format(name="Rahul", age=20))  # Keyword arguments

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
print(name , type(name))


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
        print("Eligible")

# Nested loop
for i in range(3):
    for j in range(3):
        print(i, j)

# While
i = 1
while i <= 5:
    print(i)
    i += 1


# Python Loop Control Statements
# ├── break       → Stop the loop immediately
# ├── continue    → Skip current iteration and continue loop
# └── pass        → Do nothing; used as a placeholder

# break
for i in range(10):
    if i == 5:
        break
    print(i)

# continue
for i in range(5):
    if i == 2:
        continue
    print(i)

# pass
for i in range(5):
    if i == 2:
        pass
    print(i)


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
    print(i)

for i in range(5, 11):
    print(i)

for i in range(5, 11, 2):
    print(i)

for i in range(10, 0, -1):
    print(i)

# String 
for ch in "Python":
    print(ch)

# List 
for item in [10, 20, 30]:
    print(item)

# Dict 
data = {"name": "Rahul", "age": 20}
for key in data:
    print(key)

# enumerate()
names = ["A", "B", "C"]
for index, name in enumerate(names):
    print(index, name)

# zip()
names = ["A", "B"]
ages = [20, 25]
for name, age in zip(names, ages):
    print(name, age)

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

