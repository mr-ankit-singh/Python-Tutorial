# Python Decorators (Deep Dive)

# Decorator ek function hai jo doosre function ko "wrap" karke
# uska behavior modify/extend karta hai, BINA uske original code
# ko change kiye.
#
# Decorators samajhne ke liye pehle 3 core concepts samajhne zaroori hain:
# 1. Functions First-Class Citizens hote hain Python me
# 2. Functions ke andar functions define ho sakte hain (Nested Functions)
# 3. Functions ko doosre functions se RETURN kiya ja sakta hai (Closures)


# ============================================================
# PART 1: Functions are First-Class Citizens
# ============================================================

# Iska matlab: Function ko hum:
# - Variable me store kar sakte hain
# - Argument ke roop me pass kar sakte hain
# - Return value ke roop me return kar sakte hain
# Bilkul normal values (int, string) jaisa treat hota hai.

def greet(name):
    return f"Hello, {name}!"

# Function ko variable me store karna
say_hello = greet
print(say_hello("Ankit"))   # Output: Hello, Ankit!


# Function ko argument ke roop me pass karna

def greet(name):
    return f"Hello, {name}!"

def call_function(func, value):
    return func(value)

print(call_function(greet, "Rahul"))   # Output: Hello, Rahul!


# Function ko return karna

def outer():
    def inner():
        return "Main inner function hoon"
    return inner

my_func = outer()
print(my_func())   # Output: Main inner function hoon


# ============================================================
# PART 2: Scope, LEGB Rule & Closures (Decorators ki foundation)
# ============================================================

# 1. What is Scope?
# Scope ka matlab hai ki variable ko program ke kis part mein access kar sakte hain.
# Python mein variables different scopes mein define hote hain.

# 2. LEGB Rule (Variable Search Order)
# Python kisi variable ko search karne ke liye LEGB rule follow karta hai.
# L -> Local Scope (Variable jo current function ke andar define hota hai)
# E -> Enclosing Scope (Variable jo current function ke outer function mein define hota hai)
# G -> Global Scope (Variable jo function ke bahar, module level par define hota hai)
# B -> Built-in Scope (Python ke predefined names jaise print(), len(), sum(), range()).

# Example 1: Local Scope
def greet():
    name = "Ankit"
    print(name)
greet()  # Output: Ankit


# Example 2: Enclosing Scope
def outer():
    name = "Ankit"
    def inner():
        print(name)
    inner()
outer()

# Example 3: Global Scope
name = "Ankit"
def greet():
    print(name)
greet()

# Example 4: Built-in Scope
numbers = [10, 20, 30, 40]
print(len(numbers))
print(sum(numbers))

# Example 5: LEGB Search Order
name = "Global"
def outer():
    name = "Enclosing"
    def inner():
        name = "Local"
        print(name)
    inner()
outer()   # Output: Local

# Python variable ko sabse pehle Local scope mein search karta hai.
# Agar wahan nahi mile toh Enclosing, Global aur Built-in mein search karta hai.

# 3. What is Closure?
# Closure ek function hai jo apne "enclosing scope" ki variables
# ko yaad rakhta hai, chahe outer function khatam ho chuka ho.

def outer_function(msg):
    def inner_function():
        print(msg)     # msg outer function ka variable hai, phir bhi accessible
    return inner_function

hello_func = outer_function("Hello!")
bye_func = outer_function("Bye!")

hello_func()   # Output: Hello!
bye_func()     # Output: Bye!

# Dono functions apna apna "msg" yaad rakhte hain - ISI ko Closure kehte hain.
# Decorators internally isi concept ka use karte hain.

# Closure with Multiple Variables
def student(name, age):
    def details():
        print(f"Name: {name}, Age: {age}")
    return details

student1 = student("Ankit", 25)
student2 = student("Rahul", 22)

student1()  # Name: Ankit, Age: 25
student2()  # Name: Rahul, Age: 22

# nonlocal Keyword in Closure
# nonlocal keyword enclosing function ke variable ko modify karta hai.
# Iska use inner function ke andar outer function ke variable ko update karne ke liye hota hai.
def counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        print(count)
    return increment

count_func = counter()

count_func()    # 1
count_func()    # 2
count_func()    # 3


def balance_account():
    balance = 1000
    def deposit(amount):
        nonlocal balance
        balance += amount
        print("Balance:", balance)
    return deposit

account = balance_account()

account(500)    # Balance: 1500
account(1000)   # Balance: 2500



# ============================================================
# PART 3: Simple Decorator - Step by Step
# ============================================================

# Decorator ek function hai jo:
# 1. Ek function ko argument me leta hai
# 2. Uske andar ek "wrapper" function define karta hai
# 3. Wrapper function original function ko call karta hai + extra kaam karta hai
# 4. Wrapper function ko return karta hai

def my_decorator(func):
    def wrapper():
        print("Function chalne se PEHLE...")
        func()
        print("Function chalne ke BAAD...")
    return wrapper

def say_hello():
    print("Hello!")

# Manual decoration (bina @ syntax ke)
decorated_function = my_decorator(say_hello)
decorated_function()

# Output:
# Function chalne se PEHLE...
# Hello!
# Function chalne ke BAAD...


# ============================================================
# PART 4: @ Syntax (Syntactic Sugar)
# ============================================================

# @decorator_name upar likhna, aur decorator_name(func) likhna -
# dono BILKUL same kaam karte hain. @ sirf shortcut hai.

def my_decorator(func):
    def wrapper():
        print("Function chalne se PEHLE...")
        func()
        print("Function chalne ke BAAD...")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
# Output:
# Function chalne se PEHLE...
# Hello!
# Function chalne ke BAAD...

# Ye upar wala @my_decorator likhna bilkul aisa hai jaise:
# say_hello = my_decorator(say_hello)


# ============================================================
# PART 5: Decorators with Arguments (*args, **kwargs) - IMPORTANT
# ============================================================

# Problem: Agar original function arguments leta hai,
# to wrapper function ko bhi wahi arguments accept karne padenge.
# Isliye hum *args aur **kwargs use karte hain - taaki decorator
# KISI BHI function ke sath kaam kare, chahe uske arguments kuch bhi ho.

def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Function chalne se PEHLE...")
        result = func(*args, **kwargs)
        print("Function chalne ke BAAD...")
        return result
    return wrapper

@my_decorator
def add(a, b):
    return a + b

@my_decorator
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(add(5, 3))
# Output:
# Function chalne se PEHLE...
# Function chalne ke BAAD...
# 8

print(greet("Ankit", greeting="Namaste"))
# Output:
# Function chalne se PEHLE...
# Function chalne ke BAAD...
# Namaste, Ankit!


# ============================================================
# PART 6: functools.wraps() - Original Function Identity Preserve karna
# ============================================================

# Problem: Decorator use karne ke baad, function ka __name__ aur
# __doc__ change ho jata hai (wrapper ka ho jata hai).

def my_decorator(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@my_decorator
def greet(name):
    """Ye function greet karta hai."""
    return f"Hello, {name}"

print(greet.__name__)   # Output: wrapper  (GALAT! Hume "greet" chahiye tha)
print(greet.__doc__)    # Output: None (docstring bhi kho gaya)


# Solution: @functools.wraps(func) use karo

from functools import wraps

def my_decorator(func):
    @wraps(func)     # Ye line original identity preserve karti hai
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@my_decorator
def greet(name):
    """Ye function greet karta hai."""
    return f"Hello, {name}"

print(greet.__name__)   # Output: greet  (Sahi!)
print(greet.__doc__)    # Output: Ye function greet karta hai.

# RULE: Har decorator me @wraps(func) use karna best practice hai.


# ============================================================
# PART 7: Multiple Decorators (Stacking) - Order Matters!
# ============================================================

# Jab ek function pe multiple decorators lagate hain,
# to wo NEECHE SE UPAR (bottom to top) apply hote hain.

def decorator_one(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Decorator ONE - start")
        result = func(*args, **kwargs)
        print("Decorator ONE - end")
        return result
    return wrapper

def decorator_two(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Decorator TWO - start")
        result = func(*args, **kwargs)
        print("Decorator TWO - end")
        return result
    return wrapper

@decorator_one
@decorator_two
def say_hi():
    print("Hi!")

say_hi()

# Output:
# Decorator ONE - start
# Decorator TWO - start
# Hi!
# Decorator TWO - end
# Decorator ONE - end

# Explanation:
# @decorator_one
# @decorator_two
# def say_hi(): ...
#
# Ye equivalent hai: say_hi = decorator_one(decorator_two(say_hi))
# Isliye decorator_two PEHLE apply hota hai (innermost),
# lekin execution me decorator_one ka "start" pehle print hota hai
# kyunki wo outermost wrapper hai.


# ============================================================
# PART 8: Decorators with Arguments (Decorator Factory)
# ============================================================

# Kabhi kabhi humein decorator ko khud KUCH arguments dene padte hain.
# Iske liye humein ek EXTRA function layer add karni padti hai
# (function jo decorator return karta hai).

def repeat(times):              # Ye "decorator factory" hai
    def decorator(func):        # Ye actual decorator hai
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(times=3)
def say_hello():
    print("Hello!")

say_hello()
# Output:
# Hello!
# Hello!
# Hello!

# Structure samjho:
# @repeat(times=3)  -> repeat(3) call hota hai, jo "decorator" return karta hai
# Fir "decorator(say_hello)" call hota hai, jo "wrapper" return karta hai
# Total 3 levels of nested functions: repeat -> decorator -> wrapper


# ============================================================
# PART 9: Class-Based Decorators
# ============================================================

# Decorator function ki jagah ek CLASS bhi ho sakta hai,
# bas usme __call__() method define karna padta hai.

class MyDecorator:
    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        print("Class-based decorator - PEHLE")
        result = self.func(*args, **kwargs)
        print("Class-based decorator - BAAD")
        return result

@MyDecorator
def greet(name):
    print(f"Hello, {name}!")

greet("Ankit")

# Output:
# Class-based decorator - PEHLE
# Hello, Ankit!
# Class-based decorator - BAAD

# Yaha "@MyDecorator" ka matlab hai: greet = MyDecorator(greet)
# Aur "greet('Ankit')" call karne ka matlab hai: MyDecorator_obj('Ankit')
# Isliye __call__() trigger hota hai.


# ============================================================
# PART 10: Real-World Decorator Example 1 - Timer
# ============================================================

import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} ne {end - start:.4f} seconds liye")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    return "Done"

print(slow_function())
# Output:
# slow_function ne 1.0001 seconds liye
# Done


# ============================================================
# PART 11: Real-World Decorator Example 2 - Logging
# ============================================================

from functools import wraps

def log_function_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@log_function_call
def add(a, b):
    return a + b

add(5, 3)
# Output:
# Calling add with args=(5, 3), kwargs={}
# add returned 8


# ============================================================
# PART 12: Real-World Decorator Example 3 - Authentication Check
# ============================================================

from functools import wraps

def require_login(func):
    @wraps(func)
    def wrapper(user_logged_in, *args, **kwargs):
        if not user_logged_in:
            print("Access Denied! Pehle login karo.")
            return None
        return func(user_logged_in, *args, **kwargs)
    return wrapper

@require_login
def view_dashboard(user_logged_in):
    print("Dashboard dikh raha hai...")

view_dashboard(True)    # Output: Dashboard dikh raha hai...
view_dashboard(False)   # Output: Access Denied! Pehle login karo.


# ============================================================
# PART 13: Real-World Decorator Example 4 - Retry Mechanism
# ============================================================

from functools import wraps
import random

def retry(max_attempts):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    print(f"Attempt {attempts} fail hua: {e}")
            print("Sabhi attempts fail ho gaye")
        return wrapper
    return decorator

@retry(max_attempts=3)
def unstable_function():
    if random.random() < 0.7:
        raise ValueError("Random error aaya")
    return "Success!"

# unstable_function()   # Har baar different output aa sakta hai


# ============================================================
# PART 14: Built-in Decorators in Python (OOP context)
# ============================================================

# @staticmethod, @classmethod, @property - ye bhi decorators hain,
# jo class ke andar special behavior dete hain.

class MathUtils:

    @staticmethod
    def add(a, b):
        # self/cls ki zaroorat nahi, normal function jaisa
        return a + b

    @classmethod
    def class_name(cls):
        # cls -> class ko refer karta hai, self nahi
        return cls.__name__

class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def area(self):
        # Ise method ki jagah attribute ki tarah access karte hain
        return 3.14 * self._radius ** 2

print(MathUtils.add(3, 4))         # Output: 7
print(MathUtils.class_name())      # Output: MathUtils

c = Circle(5)
print(c.area)   # Output: 78.5  (note: brackets () nahi lagaye, kyunki @property hai)


# ============================================================
# Quick Comparison
# ============================================================

# Simple Decorator          -> Function ko wrap karta hai (extra behavior add)
# Decorator with *args/**kwargs -> Kisi bhi function signature ke sath kaam karta hai
# functools.wraps           -> Original function ki identity preserve karta hai
# Multiple Decorators        -> Bottom to top order me apply hote hain
# Decorator with Arguments   -> Extra function layer (decorator factory) chahiye
# Class-based Decorator      -> __call__() method use karta hai


# ============================================================
# Most Important Decorator Use-Cases (Real World)
# ============================================================

#                    Decorators
#                        |
#        +---------------+----------------+
#        |               |                |
#    Logging          Timing          Authentication
#    Caching          Retry Logic     Validation
#    (functools)      (Rate Limiting) (Access Control)


# ============================================================
# Quick Revision
# ============================================================

# Decorator
#     -> Function jo doosre function ko wrap karke behavior extend karta hai
#
# Closure
#     -> Function jo apne outer scope ke variables yaad rakhta hai
#
# @wraps(func)
#     -> Original function ka naam/docstring preserve karta hai
#
# Decorator Factory
#     -> Decorator jo khud arguments accept karta hai
#
# Class-based Decorator
#     -> __call__() method use karke class ko decorator banana


# ============================================================
# Easy Memory Trick
# ============================================================

# Decorator          -> "WRAP THE FUNCTION"
# Closure             -> "REMEMBER OUTER SCOPE"
# @wraps              -> "KEEP ORIGINAL IDENTITY"
# *args, **kwargs     -> "ACCEPT ANYTHING"
# Decorator Factory   -> "DECORATOR WITH SETTINGS"
