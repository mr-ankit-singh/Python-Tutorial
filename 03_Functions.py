# Function

# Function Definition
# Function is a reusable block of code that performs a specific task.
# Function ko def keyword se banate hain aur naam se call karke baar-baar use kar sakte hain.
# Function arguments le sakta hai aur return keyword se value wapas de sakta hai.



# Python Functions 
#  │
#  ├── Built-in Function       → Python ke predefined functions
#  ├── User-defined Function   → Programmer khud function banata hai
#  ├── Function without args   → No parameter
#  ├── Function with args      → Parameter/arguments leta hai
#  ├── Function with return    → Value return karta hai
#  ├── Function without return → None return karta hai
#  ├── Default Argument        → Parameter ki default value
#  ├── Positional Argument     → Position ke according value pass
#  ├── Keyword Argument        → Parameter name ke saath value pass
#  ├── *args                   → Multiple positional arguments
#  ├── **kwargs                → Multiple keyword arguments
#  ├── Positional-only         → / ke left wale parameters
#  ├── Keyword-only            → * ke right wale parameters
#  ├── Lambda Function         → Anonymous/small function
#  ├── Recursive Function      → Function calls itself
#  ├── Nested Function         → Function ke andar function
#  ├── Higher-order Function   → Function ko argument/return ke roop mein use kare
#  ├── Generator Function      → yield ke through values generate kare
#  ├── Async Function          → async def se banaya function
#  └── Decorator Function      → Function ke behavior ko modify/wrap kare



# Built-in Functions 👍

# print()     → Display output
# input()     → Take input
# len()       → Return length
# type()      → Return data type
# range()     → Generate range of numbers
# sum()       → Calculate sum
# max()       → Return maximum value
# min()       → Return minimum value
# abs()       → Return absolute value
# round()     → Round a number
# sorted()    → Return sorted list
# enumerate() → Return index + value
# zip()       → Combine iterables
# map()       → Apply function to each item
# filter()    → Filter items using function
# any()       → True if any item is True
# all()       → True if all items are True


# ============================================================
# Built-in Functions
# ============================================================

# print() -> Display output
# input() -> Take input from user

print("Hello World")
name = input("Enter your name: ") 
print(name)


# len()  -> Return length
# type() -> Return data type

print(len("Python"))
print(type(10))
print(type("Python"))


# range() -> Generate a sequence of numbers

for i in range(5):
    print(i)


# sum()   -> Calculate sum
# max()   -> Return maximum value
# min()   -> Return minimum value
# abs()   -> Return absolute value
# round() -> Round a number

numbers = [10, 20, 30]
print(sum(numbers))

numbers = [10, 50, 20, 80, 30]
print(max(numbers))

numbers = [10, 50, 20, 80, 30]
print(min(numbers))

print(abs(-10))
print(abs(10))

print(round(10.56))
print(round(10.1234, 2))


# sorted() -> Return sorted list

numbers = [5, 2, 8, 1, 3]
print(sorted(numbers))          # [1, 2, 3, 5, 8] 
print(sorted(numbers[1:4]))     # [1, 2, 8]


# enumerate() -> Return index + value
# zip() -> Combine multiple iterables

names = ["Ankit", "Rahul", "Aman"]
for index, name in enumerate(names):
    print(index, name)

names = ["Ankit", "Rahul", "Aman"]
ages = [25, 26, 24]
for name, age in zip(names, ages):
    print(name, age)


# map()    -> Apply a function to each item
# filter() -> Filter items using a function

numbers = [1, 2, 3, 4]
result = map(str, numbers)
print(list(result)) # Output: ['1', '2', '3', '4']

numbers = [1, 2, 3, 4, 5, 6]
result = filter(lambda x: x % 2 == 0, numbers)
print(list(result)) # Output: [2, 4, 6]


# any() -> True if ANY item is True
# all() -> True if ALL items are True

numbers = [False, False, True]
print(any(numbers)) # Output: True

numbers = [True, True, True]
print(all(numbers)) # Output: True



# ============================================================
# Functions with different type and parameter
# ============================================================

# Basic Function → def function()
# Function with Parameter  → def function(a)
# Function with Multiple Parameters  → def function(a, b)
# Function with Return → def function(): return x
# Function with Default Argument  → def function(a=value)
# Positional Argument → function(value)
# Keyword Argument  → function(a=value)
# Multiple Positional Arguments  → def function(*args)
# Multiple Keyword Arguments  → def function(**kwargs)
# Positional-only Parameter → def function(a, /)
# Keyword-only Parameter → def function(*, a)
# Lambda Function   → lambda x: x * x
# Recursive Function → def function(): function()
# Nested Function → def outer(): def inner()
# Higher-order Function → map(func, iterable)
# Generator Function → def function(): yield x
# Decorator Function → @decorator
# Async Function → async def function()
# Type-annotated Function → def function(a: int) -> int


# 1. Basic Function → def function()

def welcome():
    print("Welcome to Python")
welcome()


# 2. Function with Parameter → def function(a)

def greet(name):
    print("Hello", name)
greet("Ankit")

def square(n):
    print(n * n)
square(5)


# 3. Function with Multiple Parameters → def function(a, b)

def add(a, b):
    print(a + b)
add(10, 20)

def introduce(name, age):
    print(name, age)
introduce("Ankit", 25)


# 4. Function with Return → def function(): return x

def add(a, b):
    return a + b
result = add(10, 20)
print(result)

def multiply(a, b):
    return a * b
result = multiply(4, 5)
print(result)


# 5. Function with Default Argument → def function(a=value)

def greet(name="Guest"):
    print("Hello", name)
greet()

def power(n, exponent=2):
    return n ** exponent
print(power(5))

def welcome(message="Welcome"):
    print(message)
welcome()


# 6. Positional Argument → function(value)

def introduce(name, city):
    print(name, city)
introduce("Ankit", "Delhi")

def divide(a, b):
    print(a / b)
divide(10, 2)


# 7. Keyword Argument → function(a=value)

def greet(name, age):
    print(name, age)
greet(name="Ankit", age=25)

def employee(name, role):
    print(name, role)
employee(role="Developer", name="Ankit")

# 8. Multiple Positional Arguments → def function(*args)

def add(*args):
    print(sum(args))
add(10, 20, 30)

def total(*numbers):
    return sum(numbers)
print(total(1, 2, 3, 4, 5))

def greet(*names):
    for name in names:
        print("Hello", name)
greet("Ankit", "Rahul", "Aman")


# 9. Multiple Keyword Arguments → def function(**kwargs)

def show(**kwargs):
    print(kwargs)
show(name="Ankit", age=25)

def user(**details):
    for key, value in details.items():
        print(key, value)
user(name="Ankit", city="Delhi")

def employee(**data):
    print(data["name"])
employee(name="Ankit", role="Developer")

def profile(**info):
    return info
print(profile(name="Ankit", age=25, role="Developer"))


# 10. Positional-only Parameter → def function(a, /)

def add(a, b, /):
    return a + b
print(add(10, 20))

def greet(name, /):
    print("Hello", name)
greet("Ankit")

def square(n, /):
    return n * n
print(square(5))

def multiply(a, b, /):
    return a * b
print(multiply(4, 5))


# 11. Keyword-only Parameter → def function(*, a)

def greet(*, name):
    print("Hello", name)
greet(name="Ankit")

def employee(*, name, role):
    print(name, role)
employee(name="Ankit", role="Developer")

def power(*, number, exponent):
    return number ** exponent
print(power(number=2, exponent=3))

def introduce(*, name, city):
    print(name, city)
introduce(name="Ankit", city="Delhi")


# 12. Lambda Function → lambda x: x * x
# Syntax : lambda input : expression 
# 1. Lambda has no return value , no name.
# 2. Lambda return a function , wiritten in one line only.

square = lambda x: x * x
print(square(5))

add = lambda a, b: a + b
print(add(10, 20))

is_even = lambda x: x % 2 == 0
print(is_even(10))


# 13. Recursive Function → def function(): function()

def countdown(n):
    if n == 0:
        print("Done!")
        return
    print(n)
    countdown(n - 1)
countdown(5)

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
print(factorial(5))

def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)
print(sum_numbers(5))

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
print(fibonacci(6))


# 14. Nested Function → def outer(): def inner()

def outer():
    def inner():
        print("Inside Inner Function")
    inner()
outer()

def outer():
    def inner():
        return "Hello from Inner"
    print(inner())
outer()

def calculator():
    def add(a, b):
        return a + b
    print(add(10, 20))
calculator()

def outer():
    message = "Hello"
    def inner():
        print(message)
    inner()
outer()


# 15. Higher-order Function → map(func, iterable)

def square(n):
    return n * n
numbers = [1, 2, 3, 4, 5]
result = map(square, numbers)
print(result)
print(list(result))

def double(n):
    return n * 2
numbers = [1, 2, 3]
print(list(map(double, numbers)))

def add_ten(n):
    return n + 10
numbers = [10, 20, 30]
print(list(map(add_ten, numbers)))

numbers = [1, 2, 3, 4]
result = map(lambda x: x * x, numbers)
print(list(result))


# 16. Generator Function → def function(): yield x

def numbers():
    yield 1
    yield 2
    yield 3
for number in numbers():
    print(number)

def count_up_to(n):
    number = 1
    while number <= n:
        yield number
        number += 1

for number in count_up_to(5):
    print(number)

def even_numbers(n):
    for number in range(n + 1):
        if number % 2 == 0:
            yield number
print(list(even_numbers(10)))

def generate_names():
    yield "Ankit"
    yield "Rahul"
    yield "Aman"
for name in generate_names():
    print(name)


# 17. Decorator Function → @decorator
# Decorator = Existing function ke around extra functionality add karna.
# Original Function
#        ↓
#    Decorator
#        ↓
# Extra functionality + Original Function

def decorator(func):
    def wrapper():
        print("Before Function")
        func()
        print("After Function")
    return wrapper

@decorator
def greet():
    print("Hello!")
greet()


def log_function(func):
    def wrapper():
        print("Function Started")
        func()
        print("Function Ended")
    return wrapper

@log_function
def welcome():
    print("Welcome!")
welcome()


def uppercase(func):
    def wrapper():
        result = func()
        print(result.upper())
    return wrapper

@uppercase
def message():
    return "hello python"
message()


def check(func):
    def wrapper():
        print("Checking...")
        func()
    return wrapper

@check
def login():
    print("Login Successful")
login()


# 18. Async Function → async def function()

import asyncio

async def greet():
    print("Hello Async")
asyncio.run(greet())


async def welcome():
    print("Welcome")
    await asyncio.sleep(1)
    print("Done")
asyncio.run(welcome())


async def get_data():
    await asyncio.sleep(1)
    return "Data Received"
print(asyncio.run(get_data()))


async def main():
    print("Start")
    await asyncio.sleep(1)
    print("End")
asyncio.run(main())


# 19. Type-annotated Function → def function(a: int) -> int

def add(a: int, b: int) -> int:
    return a + b
print(add(10, 20))


def greet(name: str) -> str:
    return "Hello " + name
print(greet("Ankit"))


def is_even(n: int) -> bool:
    return n % 2 == 0
print(is_even(10))