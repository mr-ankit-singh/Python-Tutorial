# Python Type Hints & typing Module (Deep Dive)

# Python ek DYNAMICALLY TYPED language hai - matlab hume variable
# banate waqt uska "type" batana zaroori nahi hota.
# Lekin bade projects me isse bugs pakadna mushkil ho jata hai.
#
# TYPE HINTS ek tarika hai jisse hum BATA sakte hain ki
# variable/function kis type ka data expect karta hai - lekin
# Python ye hints ko RUNTIME pe ENFORCE NAHI karta (jaise Java/C++ karte hain).
# Ye sirf "hint" hai - developers aur tools (IDE, linters) ke liye.


# ============================================================
# PART 1: Type Hints Kyu Zaroori Hain? (Motivation)
# ============================================================

# BINA type hints ke:

def add(a, b):
    return a + b

print(add(5, 3))         # Output: 8
print(add("5", "3"))     # Output: 53  (String concatenation - shayad ye nahi chahiye tha!)
print(add([1, 2], [3]))  # Output: [1, 2, 3]  (List concatenation)

# Function ka naam dekh ke pata nahi chalta ki ye kis type ke
# arguments ke liye bana hai. Confusing ho sakta hai bade codebase me.


# TYPE HINTS ke SATH:

def add(a: int, b: int) -> int:
    return a + b

print(add(5, 3))       # Output: 8 (sahi use)
print(add("5", "3"))   # Output: 53 (Python ROKEGA NAHI, lekin IDE WARNING dega)

# Fayde:
# 1. Code padhna aasan ho jata hai (self-documenting)
# 2. IDE (VS Code, PyCharm) autocomplete aur error detection better ho jata hai
# 3. Static type checkers (jaise "mypy") errors PEHLE hi pakad lete hain,
#    program chalane se pehle hi


# ============================================================
# PART 2: Basic Type Hints Syntax
# ============================================================

# Variable ke liye:
name: str = "Ankit"
age: int = 25
height: float = 5.9
is_student: bool = True

# Function ke liye:
# def function_name(param: type) -> return_type:

def greet(name: str) -> str:
    return f"Hello, {name}!"

def calculate_area(length: float, width: float) -> float:
    return length * width

print(greet("Ankit"))              # Output: Hello, Ankit!
print(calculate_area(5.0, 3.0))    # Output: 15.0


# Function jo kuch return NAHI karta -> return type "None"

def print_message(message: str) -> None:
    print(message)

print_message("Hi!")   # Output: Hi!


# ============================================================
# PART 3: typing Module - Zyada Complex Types ke liye
# ============================================================

# Basic types (int, str, float, bool) khud hi kaam kar jaate hain.
# Lekin List, Dict, Tuple, ya "ye ya wo" jaisi complex cheezon ke
# liye humein "typing" module chahiye hota hai.

from typing import List, Dict, Tuple, Set

# List of integers
numbers: List[int] = [1, 2, 3, 4]

# Dictionary with string keys and int values
student_marks: Dict[str, int] = {"Ankit": 90, "Rahul": 85}

# Tuple with FIXED types in order
coordinates: Tuple[int, int] = (10, 20)

# Set of strings
unique_names: Set[str] = {"Ankit", "Rahul", "Aman"}

print(numbers)          # Output: [1, 2, 3, 4]
print(student_marks)    # Output: {'Ankit': 90, 'Rahul': 85}
print(coordinates)      # Output: (10, 20)
print(unique_names)     # Output: {'Ankit', 'Rahul', 'Aman'}


# NOTE (IMPORTANT - Modern Python 3.9+):
# Ab List[int], Dict[str, int] jaisa likhna "typing" module se
# import kiye bina bhi kar sakte hain - direct built-in types use karo:

numbers: list[int] = [1, 2, 3]              # Python 3.9+ (No import needed)
student_marks: dict[str, int] = {"Ankit": 90}  # Python 3.9+

# Purane Python versions (3.8 aur pehle) me "typing" module se
# List, Dict, Tuple import karna ZAROORI tha. Naye code me
# lowercase (list, dict, tuple) use karna PREFERRED hai.


# ============================================================
# PART 4: Function ke Andar List/Dict Type Hints
# ============================================================

from typing import List, Dict

def get_total_marks(marks: List[int]) -> int:
    return sum(marks)

def get_average_marks(students: Dict[str, int]) -> float:
    return sum(students.values()) / len(students)

print(get_total_marks([80, 90, 85]))              # Output: 255
print(get_average_marks({"Ankit": 90, "Rahul": 80}))  # Output: 85.0


# Nested types: List of Tuples, Dict of Lists, etc.

from typing import List, Dict, Tuple

# List of (name, age) tuples
students: List[Tuple[str, int]] = [("Ankit", 25), ("Rahul", 22)]

# Dictionary where each key maps to a LIST of values
class_students: Dict[str, List[str]] = {
    "CSE": ["Ankit", "Rahul"],
    "ECE": ["Aman"]
}

print(students)          # Output: [('Ankit', 25), ('Rahul', 22)]
print(class_students)    # Output: {'CSE': ['Ankit', 'Rahul'], 'ECE': ['Aman']}


# ============================================================
# PART 5: Optional - Jab Value None Bhi Ho Sakti Hai
# ============================================================

# Optional[X] ka matlab hai: value X type ki ho sakti hai, YA phir None.
# Ye bahut common hai jab function kabhi kabhi kuch nahi return karta.

from typing import Optional

def find_student(student_id: int) -> Optional[str]:
    students = {1: "Ankit", 2: "Rahul"}
    return students.get(student_id)   # Agar id na mile to None milega

print(find_student(1))   # Output: Ankit
print(find_student(5))   # Output: None (koi error nahi, ye EXPECTED behavior hai)


# Optional[str] is SAME as: Union[str, None]
# (Union ke baare me next part me detail se padhenge)

def get_username(user_id: int, default: Optional[str] = None) -> str:
    if default is None:
        return "Guest"
    return default

print(get_username(1))              # Output: Guest
print(get_username(1, "Ankit"))     # Output: Ankit


# ============================================================
# PART 6: Union - Multiple Possible Types
# ============================================================

# Union[X, Y] ka matlab hai: value X type ki ho sakti hai YA Y type ki.
# Useful jab function multiple types accept kar sakta hai.

from typing import Union

def process_id(user_id: Union[int, str]) -> str:
    return f"Processing ID: {user_id}"

print(process_id(101))       # Output: Processing ID: 101
print(process_id("ABC123"))  # Output: Processing ID: ABC123


# Modern Syntax (Python 3.10+): "|" operator use kar sakte hain
# Union ki jagah - ye zyada readable hai

def process_id_new(user_id: int | str) -> str:
    return f"Processing ID: {user_id}"

# Optional bhi is naye syntax me likh sakte hain:
def find_student_new(student_id: int) -> str | None:
    students = {1: "Ankit"}
    return students.get(student_id)


# ============================================================
# PART 7: Any - Jab Type Restriction Nahi Chahiye
# ============================================================

# Any ka matlab hai: KOI BHI type ho sakta hai (type checking effectively OFF).
# Isse zyada use karna avoid karna chahiye, kyunki ye type hints ka
# poora fayda hi khatam kar deta hai. Lekin kabhi kabhi zaroori hota hai
# (jaise JSON data handle karte waqt, jiska structure pata nahi hota).

from typing import Any

def process_data(data: Any) -> None:
    print(f"Processing: {data}")

process_data(42)          # Output: Processing: 42
process_data("Hello")     # Output: Processing: Hello
process_data([1, 2, 3])   # Output: Processing: [1, 2, 3]


# ============================================================
# PART 8: Callable - Function ko Type Hint Dena
# ============================================================

# Callable[[ArgTypes], ReturnType] batata hai ki parameter
# EK FUNCTION hai, jiske arguments aur return type kya honge.

from typing import Callable

def apply_operation(a: int, b: int, operation: Callable[[int, int], int]) -> int:
    return operation(a, b)

def add(x: int, y: int) -> int:
    return x + y

def multiply(x: int, y: int) -> int:
    return x * y

print(apply_operation(5, 3, add))        # Output: 8
print(apply_operation(5, 3, multiply))   # Output: 15

# Callable[[int, int], int] ka matlab:
# - Function 2 integers leta hai (arguments)
# - Function ek integer return karta hai


# Callable with lambda

square: Callable[[int], int] = lambda x: x * x
print(square(5))   # Output: 25


# ============================================================
# PART 9: TypeVar - Generic Types Banane ke liye
# ============================================================

# Kabhi hum aisa function likhna chahte hain jo KISI BHI type ke
# saath kaam kare, lekin INPUT aur OUTPUT ka type SAME rahe.
# Isko "Generics" kehte hain, aur TypeVar isse implement karta hai.

from typing import TypeVar, List

T = TypeVar("T")   # T ek "placeholder" type hai

def get_first_element(items: List[T]) -> T:
    return items[0]

print(get_first_element([1, 2, 3]))          # Output: 1  (T = int yaha)
print(get_first_element(["a", "b", "c"]))    # Output: a  (T = str yaha)

# Fayda: Agar hum List[int] pass karein, to return type bhi int hoga
# (int, not str). Type checker (mypy) isse enforce kar sakta hai.


# Generic function with multiple TypeVars

from typing import TypeVar, Tuple

K = TypeVar("K")
V = TypeVar("V")

def swap_pair(pair: Tuple[K, V]) -> Tuple[V, K]:
    return (pair[1], pair[0])

print(swap_pair((1, "Ankit")))   # Output: ('Ankit', 1)


# ============================================================
# PART 10: Generic Classes
# ============================================================

# Class ko bhi Generic banaya ja sakta hai TypeVar ke sath,
# taaki wo class kisi bhi type ke data ke sath kaam kar sake.

from typing import TypeVar, Generic, List

T = TypeVar("T")

class Stack(Generic[T]):
    def __init__(self) -> None:
        self.items: List[T] = []

    def push(self, item: T) -> None:
        self.items.append(item)

    def pop(self) -> T:
        return self.items.pop()

    def is_empty(self) -> bool:
        return len(self.items) == 0

# Stack of integers
int_stack: Stack[int] = Stack()
int_stack.push(1)
int_stack.push(2)
print(int_stack.pop())   # Output: 2

# Stack of strings
str_stack: Stack[str] = Stack()
str_stack.push("Ankit")
str_stack.push("Rahul")
print(str_stack.pop())   # Output: Rahul


# ============================================================
# PART 11: Literal - Specific/Fixed Values Restrict Karna
# ============================================================

# Literal batata hai ki variable/parameter ki value
# SIRF DIYE GAYE SPECIFIC values me se ek ho sakti hai.

from typing import Literal

def set_status(status: Literal["active", "inactive", "pending"]) -> None:
    print(f"Status set to: {status}")

set_status("active")     # Output: Status set to: active
set_status("pending")    # Output: Status set to: pending
# set_status("unknown")  # Type checker ERROR dega (lekin runtime pe chal jayega)


# ============================================================
# PART 12: TypedDict - Dictionary ka STRICT Structure Define Karna
# ============================================================

# Normal Dict[str, Any] batata hai ki keys strings hain aur
# values kuch bhi ho sakti hain - lekin structure clear nahi hota.
# TypedDict se hum EXACT structure define kar sakte hain
# (jaise ek "schema" dictionary ke liye).

from typing import TypedDict

class Student(TypedDict):
    name: str
    age: int
    branch: str

student1: Student = {
    "name": "Ankit",
    "age": 21,
    "branch": "CSE"
}

print(student1)   # Output: {'name': 'Ankit', 'age': 21, 'branch': 'CSE'}

# Type checker isse ye ENSURE karega ki:
# - Saari required keys (name, age, branch) present hon
# - Har key ki value sahi type ki ho


# TypedDict with Optional fields

from typing import TypedDict, Optional

class Employee(TypedDict, total=False):   # total=False -> saari keys optional
    name: str
    salary: float

emp: Employee = {"name": "Ankit"}   # salary na dena bhi valid hai
print(emp)   # Output: {'name': 'Ankit'}


# ============================================================
# PART 13: dataclasses ke Sath Type Hints (Bahut Common Combo)
# ============================================================

# dataclass Python ka built-in decorator hai jo boilerplate class
# code (jaise __init__) khud-ba-khud generate kar deta hai,
# aur type hints ke sath bahut acchi tarah kaam karta hai.

from dataclasses import dataclass

@dataclass
class Student:
    name: str
    age: int
    branch: str = "CSE"    # Default value bhi de sakte hain

student1 = Student(name="Ankit", age=21)
print(student1)   
# Output: Student(name='Ankit', age=21, branch='CSE')

print(student1.name)   # Output: Ankit

# Dekho - humne __init__, __repr__ khud nahi likha,
# @dataclass ne type hints dekh ke automatically bana diya!


# ============================================================
# PART 14: mypy - Type Checker Tool (Concept)
# ============================================================

# Python khud runtime pe type hints ko ENFORCE nahi karta.
# Isliye "mypy" naam ka ek TOOL use hota hai jo aapke code ko
# PEHLE SE (bina run kiye) check karta hai ki type hints sahi
# follow ho rahe hain ya nahi.

# Install: pip install mypy
# Run: mypy your_file.py

def add(a: int, b: int) -> int:
    return a + b

result = add("5", "3")   # Ye Python me CHAL jayega bina error ke!
# Lekin "mypy your_file.py" chalane pe ye ERROR dega:
# error: Argument 1 to "add" has incompatible type "str"; expected "int"

# Real projects me mypy CI/CD pipeline me use hota hai taaki
# type-related bugs commit hone se PEHLE hi pakde jaayein.


# ============================================================
# PART 15: Type Aliases - Complex Types ko Naam Dena
# ============================================================

# Jab type hint bahut lamba/complex ho jaye, to usko ek
# chhote naam (alias) se define kar sakte hain - code padhna aasan hota hai.

from typing import Dict, List, Tuple

# Bina alias ke (confusing):
def process(data: Dict[str, List[Tuple[int, str]]]) -> None:
    pass

# Alias ke SATH (readable):
StudentRecords = Dict[str, List[Tuple[int, str]]]

def process_v2(data: StudentRecords) -> None:
    pass

# Modern syntax (Python 3.12+): "type" keyword bhi use kar sakte hain
# type StudentRecords = Dict[str, List[Tuple[int, str]]]


# ============================================================
# PART 16: Real-World Example - Function Signatures ka Complete Use
# ============================================================

from typing import List, Dict, Optional, Union

def get_student_by_id(
    student_id: int,
    database: Dict[int, str]
) -> Optional[str]:
    return database.get(student_id)


def calculate_statistics(
    numbers: List[Union[int, float]]
) -> Dict[str, float]:
    return {
        "sum": sum(numbers),
        "average": sum(numbers) / len(numbers),
        "max": max(numbers),
        "min": min(numbers)
    }


database = {1: "Ankit", 2: "Rahul"}
print(get_student_by_id(1, database))   # Output: Ankit
print(get_student_by_id(5, database))   # Output: None

stats = calculate_statistics([10, 20, 30.5, 40])
print(stats)
# Output: {'sum': 100.5, 'average': 25.125, 'max': 40, 'min': 10}


# ============================================================
# Quick Comparison
# ============================================================

# int, str, float, bool     -> Basic types (built-in, no import needed)
# list[X], dict[K, V]        -> Container types (Python 3.9+, no import needed)
# List[X], Dict[K, V]        -> Container types (older syntax, from typing import)
# Optional[X]                -> X ya None
# Union[X, Y] / X | Y        -> X ya Y (multiple types)
# Any                        -> Koi bhi type (type checking off)
# Callable[[Args], Return]   -> Function ka type hint
# TypeVar                    -> Generic placeholder type
# Generic[T]                 -> Generic class banane ke liye
# Literal["a", "b"]          -> Fixed/specific values allowed
# TypedDict                  -> Dictionary ka strict structure


# ============================================================
# Most Important typing Use-Cases
# ============================================================

#                    Type Hints
#                        |
#        +---------------+----------------+
#        |               |                |
#  Function Signatures  Data Structures  Generic/Reusable Code
#  (params, return)     (List, Dict,     (TypeVar, Generic,
#                        TypedDict)       Callable)


# ============================================================
# Quick Revision
# ============================================================

# Type Hints
#     -> Batate hain function/variable kis type ka data expect karta hai
#     -> Runtime pe ENFORCE nahi hote, sirf hint hain
#
# typing module
#     -> Complex types (List, Dict, Optional, Union, etc.) ke liye
#
# Optional[X]
#     -> X ya None
#
# Union[X, Y]
#     -> X ya Y (Python 3.10+ me "X | Y" bhi likh sakte hain)
#
# TypeVar / Generic
#     -> Reusable, type-safe generic code banane ke liye
#
# mypy
#     -> Static type checker jo bugs run karne se PEHLE pakadta hai


# ============================================================
# Easy Memory Trick
# ============================================================

# int, str, float       -> "BASIC HINT"
# List[X], Dict[K, V]   -> "CONTAINER HINT"
# Optional[X]           -> "MAYBE NONE"
# Union[X, Y]           -> "EITHER THIS OR THAT"
# Any                   -> "NO RESTRICTION"
# Callable              -> "THIS IS A FUNCTION"
# TypeVar/Generic       -> "WORKS WITH ANY TYPE, SAME TYPE IN-OUT"
# TypedDict             -> "STRICT DICTIONARY SHAPE"
# mypy                  -> "CHECK BEFORE RUNNING"
