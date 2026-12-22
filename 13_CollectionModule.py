# Python Collections Module

# collections is a built-in Python module.
# It provides specialized container data types that are more powerful/useful 
# for specific situations than normal list, tuple, dict, and set.


# Important Classes in collections Module
'''
  1. Counter     -> Count occurrences of elements
  2. defaultdict -> Dictionary with a default value
  3. OrderedDict -> Dictionary that explicitly provides ordered-dict operations
  4. deque       -> Double-ended queue
  5. namedtuple  -> Tuple with named fields
  6. ChainMap    -> Combine multiple dictionaries into one view
'''




# ============================================================
# 1. Counter
# ============================================================

# Counter is used to count how many times each element occurs.
# Useful in:
# - Frequency counting
# - Duplicate detection
# - Character frequency
# - DSA problems
# - Anagram problems

from collections import Counter
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
count = Counter(numbers)
print(count)    # Output: Counter({4: 4, 3: 3, 2: 2, 1: 1})


# Counter with String
from collections import Counter
text = "banana"
count = Counter(text)
print(count)    # Output: Counter({'a': 3, 'n': 2, 'b': 1})


# Access count of an element
from collections import Counter
text = "banana"
count = Counter(text)
print(count["a"])  # Output: 3
print(count["n"])  # Output: 2
print(count["z"])  # Output: 0


# most_common()
# kaunse elements sabse zyada baar aaye hain aur kitni baar aaye hain.
from collections import Counter
numbers = [1, 1, 1, 2, 2, 3, 3, 3, 3]
count = Counter(numbers)
print(count.most_common())  # Output: [(3, 4), (1, 3), (2, 2)]

# Get top 2 most common elements
print(count.most_common(2)) # Output: [(3, 4), (1, 3)]

# Counter update()
count = Counter([1, 2, 2, 3])
count.update([2, 3, 3, 4])
print(count)  # Output: Counter({2: 3, 3: 3, 1: 1, 4: 1})


# Counter Example: Find duplicate elements
from collections import Counter
numbers = [1, 2, 3, 2, 4, 5, 3, 2]
count = Counter(numbers)
for number, frequency in count.items():
    if frequency > 1:
        print(number, frequency)

# Output:
# 2 3
# 3 2


# Counter Example: Character Frequency
from collections import Counter
text = "programming"
count = Counter(text)
print(count) 
# Counter({'r': 2, 'g': 2, 'm': 2, 'p': 1, 'o': 1, 'a': 1, 'i': 1, 'n': 1})




# ============================================================
# 2. defaultdict
# ============================================================

# defaultdict is similar to a normal dictionary,but it automatically
# creates a default value when a key does not exist.
# Useful in:
# - Grouping data
# - Counting
# - Graph adjacency list
# - Avoiding KeyError
# - DSA problems


# Normal Dictionary Problem
data = {}

# data["name"].append("Ankit")
# This will give: KeyError: 'name'


# defaultdict Solution
from collections import defaultdict
data = defaultdict(list)

data["name"].append("Ankit")
data["name"].append("Rahul")
print(data)

# Output:
# defaultdict(<class 'list'>,
# {'name': ['Ankit', 'Rahul']})


# defaultdict with int
from collections import defaultdict
count = defaultdict(int)

count["apple"] += 1
count["apple"] += 1
count["banana"] += 1

print(count)

# Output:
# defaultdict(<class 'int'>,
# {'apple': 2, 'banana': 1})


# Why does this work?

# defaultdict(int) gives default value 0
# count["apple"] += 1
# First:
# count["apple"] = 0
# Then:
# 0 + 1 = 1


# defaultdict with list
from collections import defaultdict
students = defaultdict(list)

students["class1"].append("Ankit")
students["class1"].append("Rahul")
students["class2"].append("Aman")

print(students)

# Output:
# {
#   'class1': ['Ankit', 'Rahul'],
#   'class2': ['Aman']
# }


# defaultdict Example: Grouping
from collections import defaultdict
students = [
    ("CSE", "Ankit"),
    ("CSE", "Rahul"),
    ("ECE", "Aman"),
    ("ECE", "Rohit")
]

groups = defaultdict(list)

for branch, name in students:
    groups[branch].append(name)

print(groups)

# Output:
# {
#   'CSE': ['Ankit', 'Rahul'],
#   'ECE': ['Aman', 'Rohit']
# }




# ============================================================
# 3. deque
# ============================================================

# deque means: Double Ended Queue
# It allows fast insertion and deletion from both left and right sides.
# Useful in:
# - Queue
# - Stack
# - BFS
# - Sliding Window
# - Task scheduling
# - Adding/removing from both ends

# ============================================================
#  Important deque methods / properties
# ============================================================
'''
  Naming used below:
    dq       -> deque object            e.g. dq = deque([10, 20, 30])
    val      -> koi ek value/element    e.g. 40
    idx      -> index (position)        e.g. 0, 1, 2 ...
    iterable -> list/tuple/string etc.  e.g. [40, 50]
    steps    -> kitni positions rotate karna hai

  ---------------- ADD ----------------
  dq.append(val)          -> val ko RIGHT end pe add karo
  dq.appendleft(val)      -> val ko LEFT end pe add karo
  dq.extend(iterable)     -> iterable ke saare elements RIGHT end pe add karo
  dq.extendleft(iterable) -> iterable ke saare elements LEFT end pe add karo
  dq.insert(idx, val)     -> idx position pe val insert karo

  --------------- REMOVE ---------------
  dq.pop()                -> RIGHT end se element remove karke return karo
  dq.popleft()            -> LEFT end se element remove karke return karo
  dq.remove(val)          -> val ki FIRST occurrence remove karo (na mile to ValueError)
  dq.clear()              -> saare elements remove karo

  --------------- SEARCH ---------------
  dq.count(val)           -> val kitni baar aaya hai
  dq.index(val)           -> val ka FIRST idx batao (na mile to ValueError)
  val in dq               -> True agar val deque me hai

  --------------- ACCESS ---------------
  dq[idx]                 -> idx position ki value lo
  dq[idx] = val           -> idx position ki value update karo
  len(dq)                 -> total elements kitne hain

  --------------- REORDER --------------
  dq.rotate(steps)        -> steps positions RIGHT rotate (steps positive)
  dq.rotate(-steps)       -> steps positions LEFT rotate  (steps negative)
  dq.reverse()            -> deque ko in-place ulta karo

  ---------------- OTHER ---------------
  dq.copy()               -> shallow copy banao
  dq.maxlen               -> deque ka maximum size (deque(iterable, maxlen=3))
'''

from collections import deque
numbers = deque([1, 2, 3, 4])
print(numbers) # Output: deque([1, 2, 3, 4])


# append() & appendleft() 👻
from collections import deque
numbers = deque([1, 2, 3])
numbers.append(4)
print(numbers)  # Output: deque([1, 2, 3, 4])

numbers = deque([2, 3, 4])
numbers.appendleft(1)
print(numbers)  # Output: deque([1, 2, 3, 4])


# extend() & extendleft() 👻
from collections import deque
numbers = deque([1, 2, 3])
numbers.extend([4, 5, 6])
print(numbers)  # Output: deque([1, 2, 3, 4, 5, 6])

# Note:
# Elements are added one by one from the left,
# so their order becomes reversed.
numbers = deque([4, 5, 6])
numbers.extendleft([1, 2, 3])
print(numbers)  # Output: deque([3, 2, 1, 4, 5, 6])


# pop() & popleft() 👻
from collections import deque
numbers = deque([1, 2, 3, 4])
value = numbers.pop()
print(value)    # Output: 4
print(numbers)  # Output: deque([1, 2, 3])

numbers = deque([1, 2, 3, 4])
value = numbers.popleft()
print(value)    # Output: 1
print(numbers)  # Output: deque([2, 3, 4])


# insert() & remove() & count() 👻
from collections import deque
numbers = deque([10, 20, 30, 40])
numbers.insert(2, 25)
print(numbers)  # Output: deque([10, 20, 25, 30, 40])

numbers = deque([10, 20, 30, 20, 40])
numbers.remove(20)
print(numbers)  # Output: deque([10, 30, 20, 40])

numbers = deque([10, 20, 20, 30, 20, 40])
print(numbers.count(20))    # Output: 3
print(numbers.count(50))    # Output: 0


# index() 👻
# Returns the index of the FIRST occurrence.
from collections import deque
numbers = deque([10, 20, 30, 20, 40])
print(numbers.index(20))    # Output: 1
print(numbers.index(40))    # Output: 4


# rotate() & rotate(-n)
from collections import deque
numbers = deque([1, 2, 3, 4, 5])
numbers.rotate(2)
print(numbers)    # Output:  deque([4, 5, 1, 2, 3])

numbers = deque([1, 2, 3, 4, 5])
numbers.rotate(-2)
print(numbers)  # Output: deque([3, 4, 5, 1, 2])


# copy()
from collections import deque
# Creates a shallow copy of the deque.
numbers = deque([1, 2, 3])
new_numbers = numbers.copy()
print(new_numbers)  # Output: deque([1, 2, 3])

# Changing copy does not change original.
new_numbers.append(4)
print(numbers)      # Output: deque([1, 2, 3])
print(new_numbers)  # Output: deque([1, 2, 3, 4])



# Example: Stack
from collections import deque
stack = deque()
stack.append(10)
stack.append(20)
stack.append(30)
print(stack)
print(stack.pop())  # Output: 30
print(stack.pop())  # Output: 20


# Example: Queue
from collections import deque
queue = deque()
queue.append("Ankit")
queue.append("Rahul")
queue.append("Aman")
print(queue)  # Output: deque(['Ankit', 'Rahul', 'Aman'])

# First person leaves first
print(queue.popleft())  # Output: Ankit
print(queue)            # Output: deque(['Rahul', 'Aman'])



# ============================================================
# 4. namedtuple
# ============================================================

# namedtuple creates a tuple with named fields.

# Normal tuple:
student = ("Ankit", 25, "CSE")

# Access:
# student[0]
# student[1]
# student[2]
#
# namedtuple allows:
# student.name
# student.age
# student.branch


from collections import namedtuple
Student = namedtuple("Student", ["name", "age", "branch"])
student = Student("Ankit", 25, "CSE")
print(student)  # Output: Student(name='Ankit', age=25, branch='CSE')
print(student.name)     # Output: Ankit
print(student.age)      # Output: 25
print(student.branch)   # Output: CSE


# namedtuple Example
Employee = namedtuple(
    "Employee",
    ["id", "name", "salary"]
)
employee = Employee(101, "Ankit", 50000)
print(employee.id)      # Output: 101
print(employee.name)    # Output: Ankit
print(employee.salary)  # Output: 50000

# Important:
# namedtuple is immutable like a normal tuple.
# Tuple ki tarah unpack bhi kar sakte ho

'''
    Student = namedtuple(...)
           ↓
       Student type
           ↓
    student = Student("Ankit", 25, "CSE")
           ↓
    ┌─────────────────────────┐
    │ name   → "Ankit"        │
    │ age    → 25             │
    │ branch → "CSE"          │
    └─────────────────────────┘
           ↓
    student.name
    student.age
    student.branch
'''


# ============================================================
# 5. OrderedDict
# ============================================================

# OrderedDict is a specialized dictionary from the collections module.
# Modern Python dictionaries already preserve insertion order, 
# so OrderedDict is less commonly needed in new code.
#
# It is still useful when you specifically need OrderedDict-specific 
# operations.
#
# Useful when:
# - You need OrderedDict-specific behavior
# - Reordering dictionary keys
# - Legacy code

from collections import OrderedDict

data = OrderedDict()
data["name"] = "Ankit"
data["age"] = 25
data["city"] = "Delhi"

print(data)

# Output:
# OrderedDict([
#     ('name', 'Ankit'),
#     ('age', 25),
#     ('city', 'Delhi')
# ])

# move_to_end()
data = OrderedDict([
    ("a", 1),
    ("b", 2),
    ("c", 3)
])
data.move_to_end("a")
print(data)

# Output:
# OrderedDict([
#     ('b', 2),
#     ('c', 3),
#     ('a', 1)
# ])


# Move to beginning
data.move_to_end("a", last=False)
print(data)

# Output:
# OrderedDict([
#     ('a', 1),
#     ('b', 2),
#     ('c', 3)
# ])



# ============================================================
# 6. ChainMap
# ============================================================

# ChainMap combines multiple dictionaries into a single view.

from collections import ChainMap
dict1 = {
    "name": "Ankit",
    "age": 25
}

dict2 = {
    "city": "Delhi",
    "country": "India"
}

data = ChainMap(dict1, dict2)

print(data)
print(data["name"])     # Output: Ankit
print(data["city"])     # Output: Delhi
print(data["country"])  # Output: India


# ChainMap Search Order

dict1 = {
    "name": "Ankit",
    "age": 25
}

dict2 = {
    "name": "Rahul",
    "city": "Delhi"
}

data = ChainMap(dict1, dict2)
print(data["name"]) # Output: Ankit

# Because dict1 is searched first.


# ============================================================
# ChainMap Practical Example
# ============================================================

# Suppose we have:
# User settings
# Default settings


default_settings = {
    "theme": "light",
    "language": "English",
    "font_size": 14
}

user_settings = {
    "theme": "dark"
}

settings = ChainMap(user_settings, default_settings)

print(settings["theme"])        # Output: dark
print(settings["language"])     # Output: English
print(settings["font_size"])    # Output: 14



# ============================================================
# 7. Counter Important Methods
# ============================================================

numbers = [1, 1, 2, 2, 2, 3]

count = Counter(numbers)

# elements() → Returns elements according to their frequency
print(list(count.elements())) # Output: [1, 1, 2, 2, 2, 3]

# most_common()
print(count.most_common())    # Output: [(2, 3), (1, 2), (3, 1)]

# total()
print(count.total())        # Output: 6


# ============================================================
# 8. Counter Mathematical Operations
# ============================================================

counter1 = Counter(a=3, b=2)
counter2 = Counter(a=1, b=3)

# Addition
print(counter1 + counter2) # Output: Counter({'a': 4, 'b': 5})

# Subtraction
print(counter1 - counter2) # Output: Counter({'a': 2})

# Intersection
print(counter1 & counter2) # Output: Counter({'a': 1, 'b': 2})

# Union
print(counter1 | counter2) # Output: Counter({'a': 3, 'b': 3})


# ============================================================
# 9. Real DSA Example using Counter
# ============================================================

# Problem:
# Find the first non-repeating character.

from collections import Counter

text = "aabbcdd"
count = Counter(text)

for char in text:
    if count[char] == 1:
        print("First non-repeating character:", char)
        break

# Output:
# First non-repeating character: c


# ============================================================
# 10. Real DSA Example using deque
# ============================================================

# Queue implementation

from collections import deque

queue = deque()

queue.append(10)
queue.append(20)
queue.append(30)

while queue:
    print(queue.popleft())

# Output:
# 10
# 20
# 30


# ============================================================
# 11. Real DSA Example using defaultdict
# ============================================================

# Create adjacency list of a graph

from collections import defaultdict

graph = defaultdict(list)

graph[1].append(2)
graph[1].append(3)

graph[2].append(4)
graph[2].append(5)

print(graph)

# Output:
# {
#     1: [2, 3],
#     2: [4, 5]
# }



# ============================================================
# Most Common Syntax
# ============================================================

from collections import Counter
from collections import defaultdict
from collections import deque
from collections import namedtuple
from collections import OrderedDict
from collections import ChainMap

# Counter
count = Counter([1, 1, 2, 3])

# defaultdict
data = defaultdict(list)

# deque
queue = deque([1, 2, 3])

# namedtuple
Student = namedtuple("Student", ["name", "age"])

# OrderedDict
data = OrderedDict()

# ChainMap
data = ChainMap({}, {})



'''
# ============================================================
# Collection Classes Quick Comparison
# ============================================================

# Counter
   -> Count elements
   -> Counter([1, 1, 2, 3])

# defaultdict
   -> Dictionary with automatic default value
   -> defaultdict(list)

# deque
   -> Fast insertion/deletion from both ends
   -> deque([1, 2, 3])

# namedtuple
   -> Tuple with named fields
   -> Student(name, age)

# OrderedDict
   -> Specialized ordered dictionary operations
   -> move_to_end()

# ChainMap
   -> Combine multiple dictionaries
   -> ChainMap(dict1, dict2)

# ============================================================
# Most Important Collections for DSA
# ============================================================

                collections
                     |
        +------------+-------------+
        |            |             |
     Counter      defaultdict     deque
        |            |             |
   Frequency      Grouping       Queue
   Counting       Graph          Stack
   Duplicates     Counting       BFS


# ============================================================
# Quick Revision
# ============================================================

  Counter      -> Count frequency of elements
  defaultdict  -> Dictionary with automatic default value
  deque        -> Double-ended queue
  namedtuple   -> Tuple with named fields
  OrderedDict  -> Dictionary with specialized ordering operations
  ChainMap     -> Combine multiple dictionaries into one view

# ============================================================
# Easy Memory Trick
# ============================================================

  Counter     -> "COUNT"
  defaultdict -> "DEFAULT"
  deque       -> "DOUBLE END"
  namedtuple  -> "NAMED TUPLE"
  OrderedDict -> "ORDER"
  ChainMap    -> "COMBINE DICTS"

'''