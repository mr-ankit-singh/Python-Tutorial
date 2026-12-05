# Python dataclasses Module

# dataclasses is a built-in Python module (Python 3.7+).
# @dataclass decorator class ke liye boilerplate code KHUD generate kar deta hai:
#   __init__, __repr__, __eq__  (aur chaho to __lt__, __hash__ etc. bhi)
# Matlab: sirf fields likho, baaki sab Python sambhal lega.
#
# Kab use karein?
# Jab class ka kaam mainly DATA store karna ho (Point, Student, Employee, Node, Task...).
#
# Note: slots=True aur kw_only=True Python 3.10+ me milte hain.
# Note: Type hints sirf documentation ke liye hain, Python unhe enforce NAHI karta.


# Important Parts of dataclasses Module
'''
  1. @dataclass          -> Class ko dataclass banata hai
  2. field()             -> Field ke options (default_factory, repr, compare, init ...)
  3. Parameters          -> eq, order, frozen, slots, kw_only, unsafe_hash
  4. __post_init__       -> Object banne ke BAAD chalne wala method (validation)
  5. InitVar             -> Sirf __init__ me pass hone wala, store na hone wala field
  6. asdict / astuple    -> Dataclass ko dict / tuple me badalna
  7. replace             -> Kuch fields badal ke NAYI copy banana
  8. fields              -> Fields ki list (introspection)
  9. is_dataclass        -> Check karna ki dataclass hai ya nahi
 10. make_dataclass      -> Dynamically dataclass banana
'''


# ============================================================
# 0. Problem: Normal Class me Boilerplate
# ============================================================

# Normal class me har baar __init__, __repr__, __eq__ haath se likhna padta hai.

class PointOld:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"PointOld(x={self.x}, y={self.y})"

    def __eq__(self, other):
        return isinstance(other, PointOld) and (self.x, self.y) == (other.x, other.y)

print(PointOld(1, 2))                    # Output: PointOld(x=1, y=2)
print(PointOld(1, 2) == PointOld(1, 2))  # Output: True

# Dataclass me wahi kaam 4 line me ho jata hai (neeche dekho).


# ============================================================
# 1. Basic @dataclass
# ============================================================

# Class variables ko TYPE HINT ke saath likho, wahi fields ban jate hain.
# Auto-generate hota hai: __init__, __repr__, __eq__

from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

p = Point(1, 2)
print(p)                          # Output: Point(x=1, y=2)       (__repr__ auto)
print(p.x, p.y)                   # Output: 1 2
print(Point(1, 2) == Point(1, 2)) # Output: True                  (__eq__ auto, fields compare hote hain)
print(Point(1, 2) == Point(3, 4)) # Output: False
print(Point(1, 2) is Point(1, 2)) # Output: False                 (alag objects hain, "is" identity dekhta hai)

# Fields badal sakte ho (by default mutable hota hai)
p.x = 10
print(p)                          # Output: Point(x=10, y=2)

# Dhyan do: __eq__ sirf SAME class ke objects se compare karta hai
print(Point(1, 2) == (1, 2))      # Output: False   (tuple se barabar nahi)

# Type hints enforce NAHI hote
q = Point("a", "b")
print(q)                          # Output: Point(x='a', y='b')   (koi error nahi)


# ============================================================
# 2. Default Values
# ============================================================

# Field ko default value de sakte ho.
# Rule: Default wale fields HAMESHA bina-default wale fields ke BAAD aane chahiye.

from dataclasses import dataclass

@dataclass
class Student:
    name: str
    age: int = 18
    city: str = "Delhi"

print(Student("Ravi"))                       # Output: Student(name='Ravi', age=18, city='Delhi')
print(Student("Amit", 21))                   # Output: Student(name='Amit', age=21, city='Delhi')
print(Student("Neha", city="Pune"))          # Output: Student(name='Neha', age=18, city='Pune')

# Galat order: default ke baad non-default
try:
    @dataclass
    class Bad:
        x: int = 0
        y: int
except TypeError as e:
    print("Error:", e)      # Output: Error: non-default argument 'y' follows default argument


# ============================================================
# 3. Mutable Default -> default_factory
# ============================================================

# list, dict, set jaise mutable default seedha nahi de sakte,
# kyunki wo sab objects ke beech SHARE ho jate (famous Python bug).
# Dataclass is galti ko pakad leta hai aur ValueError deta hai.
# Solution: field(default_factory=list)  -> har object ko apni nayi list milti hai.

from dataclasses import dataclass, field

try:
    @dataclass
    class Bad:
        items: list = []
except ValueError as e:
    print("Error:", e)
    # Output: Error: mutable default <class 'list'> for field items is not allowed: use default_factory

@dataclass
class Cart:
    owner: str
    items: list = field(default_factory=list)
    prices: dict = field(default_factory=dict)

c1 = Cart("Ravi")
c2 = Cart("Amit")
c1.items.append("Pen")
print(c1.items)                  # Output: ['Pen']
print(c2.items)                  # Output: []       (alag list, share nahi hui)
print(c1)                        # Output: Cart(owner='Ravi', items=['Pen'], prices={})


# ============================================================
# 4. field() - Field ke Options
# ============================================================

# field(default=..., default_factory=..., init=True, repr=True,
#       compare=True, hash=None, kw_only=False, metadata=None)
#
#   default          -> Simple default value
#   default_factory  -> Function jo default value banaye (list, dict, set, ...)
#   init=False       -> Field __init__ ke parameter me nahi aayega
#   repr=False       -> print / repr me nahi dikhega
#   compare=False    -> == aur <, > (order) me ginti me nahi aayega
#   hash=False       -> hash me shamil nahi hoga
#   kw_only=True     -> Sirf keyword se pass hoga (Python 3.10+)
#   metadata         -> Extra info (dict), dataclass khud use nahi karta

from dataclasses import dataclass, field, fields

@dataclass
class User:
    name: str
    password: str = field(repr=False)                     # print me password nahi dikhega
    login_count: int = field(default=0, compare=False)    # == me ginti nahi hoga
    tags: list = field(default_factory=list)
    height_cm: float = field(default=0.0, metadata={"unit": "cm"})

u = User("ravi", "secret123")
print(u)
# Output: User(name='ravi', login_count=0, tags=[], height_cm=0.0)    (password gayab)

# compare=False: login_count alag hai phir bhi barabar maane jayenge
a = User("ravi", "x", login_count=5)
b = User("ravi", "x", login_count=99)
print(a == b)                                             # Output: True

# metadata padhna
print(fields(User)[-1].metadata["unit"])                  # Output: cm

# init=False: field input me nahi aata, baad me khud set hota hai
@dataclass
class Rectangle:
    width: int
    height: int
    area: int = field(init=False)

    def __post_init__(self):
        self.area = self.width * self.height

r = Rectangle(3, 4)
print(r)                                                  # Output: Rectangle(width=3, height=4, area=12)


# ============================================================
# 5. @dataclass ke Parameters
# ============================================================

# @dataclass(init=True, repr=True, eq=True, order=False,
#            unsafe_hash=False, frozen=False,
#            match_args=True, kw_only=False, slots=False)
#
#   init=False        -> __init__ generate nahi hoga
#   repr=False        -> __repr__ generate nahi hoga
#   eq=False          -> __eq__ generate nahi hoga (identity se compare hoga)
#   order=True        -> <, <=, >, >= generate honge (fields ke order me compare)
#   frozen=True       -> Immutable (fields badal nahi sakte), hashable
#   unsafe_hash=True  -> Mutable hote hue bhi __hash__ generate karo (khatarnak)
#   kw_only=True      -> Saare fields keyword-only (Python 3.10+)
#   slots=True        -> __slots__ use karta hai: kam memory, tez access (Python 3.10+)


# ============================================================
# 6. order=True - Comparison aur Sorting
# ============================================================

# order=True lagane se <, <=, >, >= bante hain.
# Comparison FIELDS ke order me hota hai (tuple ki tarah): pehle field, phir doosra...
# order=True ke liye eq=True hona zaruri hai (default me hota hi hai).

from dataclasses import dataclass

@dataclass(order=True)
class Version:
    major: int
    minor: int = 0

print(Version(1, 2) < Version(1, 3))        # Output: True
print(Version(2, 0) > Version(1, 9))        # Output: True
print(Version(1, 2) == Version(1, 2))       # Output: True

versions = [Version(2, 1), Version(1, 5), Version(1, 2)]
print(sorted(versions))
# Output: [Version(major=1, minor=2), Version(major=1, minor=5), Version(major=2, minor=1)]
print(max(versions))                        # Output: Version(major=2, minor=1)

# order=True ke bina comparison nahi chalta
@dataclass
class NoOrder:
    x: int

try:
    NoOrder(1) < NoOrder(2)
except TypeError as e:
    print("Error:", e)      # Output: Error: '<' not supported between instances of 'NoOrder' and 'NoOrder'

# Sirf ek field se compare karna ho to baaki fields me compare=False lagao
@dataclass(order=True)
class Task:
    priority: int
    name: str = field(compare=False)

from dataclasses import field
print(sorted([Task(3, "c"), Task(1, "a"), Task(2, "b")]))
# Output: [Task(priority=1, name='a'), Task(priority=2, name='b'), Task(priority=3, name='c')]


# ============================================================
# 7. frozen=True - Immutable aur Hashable
# ============================================================

# frozen=True: object banne ke baad fields badal nahi sakte (tuple jaisa).
# Fayda: Hashable ban jata hai -> set me daal sakte ho, dict ka key bana sakte ho.

from dataclasses import dataclass, FrozenInstanceError

@dataclass(frozen=True)
class FPoint:
    x: int
    y: int

fp = FPoint(1, 2)
try:
    fp.x = 10
except FrozenInstanceError as e:
    print("Error:", e)                   # Output: Error: cannot assign to field 'x'

# Hashable hai, to set aur dict me chalega
seen = {FPoint(1, 2), FPoint(1, 2), FPoint(3, 4)}
print(len(seen))                         # Output: 2        (duplicate hat gaya)
print(FPoint(1, 2) in seen)              # Output: True

d = {FPoint(0, 0): "origin"}
print(d[FPoint(0, 0)])                   # Output: origin


# ============================================================
# 8. eq aur __hash__ ka Rule (Bahut Important)
# ============================================================

# eq=True, frozen=False (DEFAULT) -> __hash__ = None  -> UNHASHABLE (set / dict key nahi bana sakte)
# eq=True, frozen=True            -> __hash__ generate hota hai   -> hashable
# eq=False                        -> object ka normal hash (identity based)
# unsafe_hash=True                -> hash generate hota hai (mutable ho to risky)

from dataclasses import dataclass

@dataclass
class Normal:
    x: int

try:
    {Normal(1)}
except TypeError as e:
    print("Error:", e)                   # Output: Error: unhashable type: 'Normal'

@dataclass(eq=False)
class IdentityBased:
    x: int

print(IdentityBased(1) == IdentityBased(1))   # Output: False    (identity compare, fields nahi)
print(len({IdentityBased(1), IdentityBased(1)}))   # Output: 2    (hashable, har object alag)


# ============================================================
# 9. __post_init__ - Validation aur Derived Fields
# ============================================================

# __init__ ke BAAD khud chalta hai.
# Use: validation, extra calculation, fields clean karna.

from dataclasses import dataclass, field

@dataclass
class Person:
    name: str
    age: int
    email: str = ""
    initials: str = field(init=False, default="")

    def __post_init__(self):
        if self.age < 0:
            raise ValueError("Age negative nahi ho sakti")
        self.name = self.name.strip().title()         # data clean karo
        self.initials = "".join(w[0] for w in self.name.split())

p = Person("  ravi kumar ", 25)
print(p)       # Output: Person(name='Ravi Kumar', age=25, email='', initials='RK')

try:
    Person("Amit", -5)
except ValueError as e:
    print("Error:", e)                              # Output: Error: Age negative nahi ho sakti


# ============================================================
# 10. InitVar - Sirf __init__ ke liye, store nahi hota
# ============================================================

# InitVar field __init__ me aata hai aur __post_init__ ko milta hai,
# lekin object ka attribute nahi banta aur repr me bhi nahi aata.
# Use: password ko plain text me store kiye bina hash banana.

from dataclasses import dataclass, field, InitVar

@dataclass
class Account:
    username: str
    password: InitVar[str]
    hashed: str = field(init=False)

    def __post_init__(self, password):
        self.hashed = password[::-1]      # demo: asli code me proper hashing karo

acc = Account("ravi", "abc123")
print(acc)                                # Output: Account(username='ravi', hashed='321cba')
print(hasattr(acc, "password"))           # Output: False   (store nahi hua)


# ============================================================
# 11. ClassVar aur Un-annotated Variables (Field nahi hote)
# ============================================================

# ClassVar se likha variable class ka hota hai, field nahi.
# Bina type hint wala variable bhi field nahi banta.

from dataclasses import dataclass, fields
from typing import ClassVar

@dataclass
class Counter:
    name: str
    total: ClassVar[int] = 0        # class variable, field nahi
    note = "hello"                  # annotation nahi, to field nahi

    def __post_init__(self):
        Counter.total += 1

Counter("a")
Counter("b")
print(Counter.total)                # Output: 2
print([f.name for f in fields(Counter)])   # Output: ['name']   (total aur note field nahi)
print(Counter("c"))                 # Output: Counter(name='c')


# ============================================================
# 12. Helper Functions: asdict, astuple, replace, fields, is_dataclass
# ============================================================

from dataclasses import dataclass, asdict, astuple, replace, fields, is_dataclass

@dataclass
class Item:
    name: str
    price: int

@dataclass
class Order:
    id: int
    items: list

o = Order(1, [Item("Pen", 10), Item("Book", 50)])

# asdict: dict banata hai (nested dataclasses bhi dict ban jate hain, deep copy)
print(asdict(Item("Pen", 10)))      # Output: {'name': 'Pen', 'price': 10}
print(asdict(o))
# Output: {'id': 1, 'items': [{'name': 'Pen', 'price': 10}, {'name': 'Book', 'price': 50}]}

# astuple: tuple banata hai
print(astuple(Item("Pen", 10)))     # Output: ('Pen', 10)

# Dataclass by default iterable nahi hota, unpack karna ho to astuple use karo
try:
    n, pr = Item("Pen", 10)
except TypeError as e:
    print("Error:", e)              # Output: Error: cannot unpack non-iterable Item object
n, pr = astuple(Item("Pen", 10))
print(n, pr)                        # Output: Pen 10

# replace: kuch fields badal ke NAYA object (original same rehta hai, frozen pe bhi chalta hai)
item = Item("Pen", 10)
new_item = replace(item, price=20)
print(item)                         # Output: Item(name='Pen', price=10)
print(new_item)                     # Output: Item(name='Pen', price=20)

# fields: field names ki list
print([f.name for f in fields(Item)])   # Output: ['name', 'price']
print([f.type for f in fields(Item)])   # Output: [<class 'str'>, <class 'int'>]

# is_dataclass
print(is_dataclass(item))           # Output: True
print(is_dataclass(Item))           # Output: True
print(is_dataclass(5))              # Output: False


# ============================================================
# 13. make_dataclass - Dynamic Dataclass
# ============================================================

from dataclasses import make_dataclass, field

Point3D = make_dataclass(
    "Point3D",
    [("x", int), ("y", int), ("z", int, field(default=0))],
)
print(Point3D(1, 2))                # Output: Point3D(x=1, y=2, z=0)


# ============================================================
# 14. Inheritance
# ============================================================

# Child class parent ke fields le leta hai (parent ke fields pehle aate hain).
# Dhyan do: Parent me default hai aur child me non-default to error aata hai.
# Solution: kw_only=True (Python 3.10+).

from dataclasses import dataclass

@dataclass
class Animal:
    name: str
    sound: str = "..."

@dataclass
class Dog(Animal):
    breed: str = "Unknown"

print(Dog("Tommy", "Woof", "Labrador"))   # Output: Dog(name='Tommy', sound='Woof', breed='Labrador')
print(Dog("Tommy"))                        # Output: Dog(name='Tommy', sound='...', breed='Unknown')

try:
    @dataclass
    class Base:
        a: int = 1

    @dataclass
    class Child(Base):
        b: int
except TypeError as e:
    print("Error:", e)          # Output: Error: non-default argument 'b' follows default argument

# Fix: kw_only=True
@dataclass
class Base2:
    a: int = 1

@dataclass(kw_only=True)
class Child2(Base2):
    b: int

print(Child2(b=5))              # Output: Child2(a=1, b=5)


# ============================================================
# 15. kw_only=True (Python 3.10+)
# ============================================================

# Saare fields sirf keyword se pass karne padte hain -> code zyada readable aur safe.

from dataclasses import dataclass

@dataclass(kw_only=True)
class Config:
    host: str
    port: int = 8080
    debug: bool = False

print(Config(host="localhost"))
# Output: Config(host='localhost', port=8080, debug=False)

try:
    Config("localhost")
except TypeError as e:
    print("Error:", e)          # Output: Error: Config.__init__() takes 1 positional argument but 2 were given


# ============================================================
# 16. slots=True (Python 3.10+)
# ============================================================

# slots=True se __dict__ nahi banta: kam memory aur thoda tez attribute access.
# Fayda lakhon objects ho to (jaise nodes). Nuksan: naye attributes add nahi kar sakte.

from dataclasses import dataclass

@dataclass(slots=True)
class SPoint:
    x: int
    y: int

sp = SPoint(1, 2)
print(hasattr(sp, "__dict__"))       # Output: False
try:
    sp.z = 5
except AttributeError as e:
    print("Error:", e)               # Output: Error: 'SPoint' object has no attribute 'z'


# ============================================================
# 17. Methods, Properties aur classmethod
# ============================================================

# Dataclass me normal class ki tarah methods, @property, @classmethod, @staticmethod likh sakte ho.

from dataclasses import dataclass

@dataclass
class Rect:
    w: float
    h: float

    @property
    def area(self):
        return self.w * self.h

    def scale(self, k):
        return Rect(self.w * k, self.h * k)

    @classmethod
    def square(cls, side):
        return cls(side, side)

r = Rect(2, 3)
print(r.area)                   # Output: 6
print(r.scale(2))               # Output: Rect(w=4, h=6)
print(Rect.square(5))           # Output: Rect(w=5, h=5)


# ============================================================
# 18. match_args - Pattern Matching (Python 3.10+)
# ============================================================

# Dataclass me __match_args__ khud ban jata hai, to match-case me use kar sakte ho.

from dataclasses import dataclass

@dataclass
class Pt:
    x: int
    y: int

def where(p):
    match p:
        case Pt(0, 0):
            return "origin"
        case Pt(0, y):
            return f"on y-axis at {y}"
        case Pt(x, 0):
            return f"on x-axis at {x}"
        case Pt(x, y):
            return f"at ({x}, {y})"

print(where(Pt(0, 0)))          # Output: origin
print(where(Pt(0, 5)))          # Output: on y-axis at 5
print(where(Pt(3, 4)))          # Output: at (3, 4)


# ============================================================
# dataclass vs namedtuple vs normal class vs dict
# ============================================================

#   Feature              dataclass     namedtuple     normal class     dict
#   ------------------------------------------------------------------------
#   Boilerplate          Kam           Kam            Zyada            Nahi
#   Mutable              Haan          Nahi           Haan             Haan
#   Immutable option     frozen=True   Default        Haath se         Nahi
#   Unpack / index       Nahi          Haan           Nahi             Nahi
#   Methods / logic      Haan          Haan           Haan             Nahi
#   Default values       Haan          Haan           Haan             -
#   Validation           __post_init__ Nahi           __init__         Nahi
#   Memory               Normal        Kam            Normal           Zyada
#   Type hints           Haan          Haan (typing)  Haan             Nahi
#   Typo wali key ka khatra Nahi       Nahi           Nahi             Haan
#
# Simple rule:
#   Sirf immutable pair / unpack chahiye -> namedtuple
#   Data + methods + validation chahiye  -> dataclass
#   Bahut hi flexible / unknown keys     -> dict


# ============================================================
# Common Errors
# ============================================================

from dataclasses import dataclass

@dataclass
class Demo:
    a: int
    b: int

# 1. Argument kam
try:
    Demo(1)
except TypeError as e:
    print("Error:", e)      # Output: Error: Demo.__init__() missing 1 required positional argument: 'b'

# 2. Argument zyada
try:
    Demo(1, 2, 3)
except TypeError as e:
    print("Error:", e)      # Output: Error: Demo.__init__() takes 3 positional arguments but 4 were given

# 3. Galat keyword
try:
    Demo(1, c=5)
except TypeError as e:
    print("Error:", e)      # Output: Error: Demo.__init__() got an unexpected keyword argument 'c'


# ============================================================
# DSA / INTERVIEW SECTION
# ============================================================

# ------------------------------------------------------------
# 1. Grid BFS with Frozen Point (visited set me use)
# ------------------------------------------------------------
# LeetCode: 1091 Shortest Path in Binary Matrix, 200 Number of Islands (style)
# frozen=True dataclass hashable hota hai, to set / dict me seedha use hota hai.
# Tuple (r, c) se behtar readable hai aur neighbors() method bhi rakh sakte ho.

from collections import deque
from dataclasses import dataclass

@dataclass(frozen=True)
class Cell:
    r: int
    c: int

    def neighbors(self):
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            yield Cell(self.r + dr, self.c + dc)

def shortest_path(grid, start, end):
    rows, cols = len(grid), len(grid[0])
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        cell, steps = queue.popleft()
        if cell == end:
            return steps
        for nxt in cell.neighbors():
            if 0 <= nxt.r < rows and 0 <= nxt.c < cols \
               and grid[nxt.r][nxt.c] != "#" and nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, steps + 1))
    return -1

grid = [
    "S..#",
    ".#..",
    "...E",
]
print(shortest_path(grid, Cell(0, 0), Cell(2, 3)))    # Output: 5


# ------------------------------------------------------------
# 2. Priority Queue / Dijkstra with order=True
# ------------------------------------------------------------
# LeetCode: 743 Network Delay Time, 787 Cheapest Flights Within K Stops
# heapq objects ko compare karta hai. order=True se dataclass compare ho jata hai.
# field(compare=False): jis field se compare nahi karna (jo comparable na ho ya tie-break me kaam na aaye).

import heapq
import math
from dataclasses import dataclass, field

@dataclass(order=True)
class State:
    dist: int
    node: str = field(compare=False)

graph = {
    "A": [("B", 1), ("C", 4)],
    "B": [("C", 2), ("D", 5)],
    "C": [("D", 1)],
    "D": [],
}

def dijkstra(graph, src):
    best = {n: math.inf for n in graph}
    best[src] = 0
    heap = [State(0, src)]
    while heap:
        cur = heapq.heappop(heap)
        if cur.dist > best[cur.node]:      # purani (stale) entry skip
            continue
        for nxt, w in graph[cur.node]:
            nd = cur.dist + w
            if nd < best[nxt]:
                best[nxt] = nd
                heapq.heappush(heap, State(nd, nxt))
    return best

print(dijkstra(graph, "A"))        # Output: {'A': 0, 'B': 1, 'C': 3, 'D': 4}


# ------------------------------------------------------------
# 3. Task Scheduler Heap with Tie-Break Counter
# ------------------------------------------------------------
# Same priority ho to insertion order se tie-break karo (FIFO).

import heapq
import itertools
from dataclasses import dataclass, field

counter = itertools.count()

@dataclass(order=True)
class Job:
    priority: int
    order: int = field(default_factory=lambda: next(counter))
    name: str = field(default="", compare=False)

heap = []
heapq.heappush(heap, Job(2, name="email"))
heapq.heappush(heap, Job(1, name="deploy"))
heapq.heappush(heap, Job(2, name="report"))
heapq.heappush(heap, Job(1, name="backup"))

print([heapq.heappop(heap).name for _ in range(4)])
# Output: ['deploy', 'backup', 'email', 'report']   (same priority me pehle aaya wo pehle)


# ------------------------------------------------------------
# 4. Interval Sorting / Merge Intervals
# ------------------------------------------------------------
# LeetCode: 56 Merge Intervals
# order=True se sorted() seedha start, phir end ke hisaab se sort karta hai.

from dataclasses import dataclass

@dataclass(order=True)
class Interval:
    start: int
    end: int

def merge_intervals(intervals):
    intervals = sorted(intervals)
    merged = [intervals[0]]
    for cur in intervals[1:]:
        last = merged[-1]
        if cur.start <= last.end:
            last.end = max(last.end, cur.end)
        else:
            merged.append(cur)
    return merged

data = [Interval(8, 10), Interval(1, 3), Interval(2, 6), Interval(15, 18)]
print(merge_intervals(data))
# Output: [Interval(start=1, end=6), Interval(start=8, end=10), Interval(start=15, end=18)]


# ------------------------------------------------------------
# 5. Linked List / Tree Node (eq=False ka Rule)
# ------------------------------------------------------------
# LeetCode: Linked List, Tree wale saare problems
# Node ke liye eq=False lagao, kyunki:
#   1. eq=True me node unhashable ho jata hai (set / dict key me nahi daal sakte,
#      cycle detection me visited set chahiye hota hai).
#   2. eq=True me == poori chain / tree ko recursively compare karta hai
#      (lambi list me RecursionError aa sakta hai aur slow hota hai).
#   eq=False me identity compare hota hai, jo interviews me chahiye hota hai.

from dataclasses import dataclass
from typing import Optional

@dataclass(eq=False)
class ListNode:
    val: int
    next: Optional["ListNode"] = None

head = ListNode(1, ListNode(2, ListNode(3)))

cur, values = head, []
while cur:
    values.append(cur.val)
    cur = cur.next
print(values)                                       # Output: [1, 2, 3]

# Cycle detection: visited set me node daal sakte ho (hashable hai)
visited = set()
cur = head
while cur and cur not in visited:
    visited.add(cur)
    cur = cur.next
print(len(visited))                                 # Output: 3

@dataclass(eq=False)
class TreeNode:
    val: int
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None

def inorder(node):
    return inorder(node.left) + [node.val] + inorder(node.right) if node else []

root = TreeNode(2, TreeNode(1), TreeNode(3))
print(inorder(root))                                # Output: [1, 2, 3]


# ------------------------------------------------------------
# 6. Memoization with Frozen Dataclass as Cache Key
# ------------------------------------------------------------
# lru_cache ke arguments hashable hone chahiye. frozen dataclass hashable hota hai.

import math
from dataclasses import dataclass
from functools import lru_cache

@dataclass(frozen=True)
class Query:
    n: int
    k: int

@lru_cache(maxsize=None)
def ncr(q):
    return math.comb(q.n, q.k)

print(ncr(Query(5, 2)))                     # Output: 10
print(ncr(Query(5, 2)))                     # Output: 10    (cache se mila)
print(ncr.cache_info().hits)                # Output: 1


# ------------------------------------------------------------
# 7. Immutable State Update with replace() (Backtracking / Search)
# ------------------------------------------------------------
# State ko badalne ke bajay replace() se naya state banao (original safe rehta hai).

from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Position:
    x: int
    y: int
    moves: int = 0

start = Position(0, 0)
step1 = replace(start, x=start.x + 1, moves=start.moves + 1)
step2 = replace(step1, y=step1.y + 1, moves=step1.moves + 1)
print(start)                                # Output: Position(x=0, y=0, moves=0)
print(step2)                                # Output: Position(x=1, y=1, moves=2)


# ------------------------------------------------------------
# 8. Sorting Objects (Employee Example)
# ------------------------------------------------------------
# attrgetter ya lambda se kisi bhi field pe sort kar sakte ho.

from dataclasses import dataclass
from operator import attrgetter

@dataclass
class Employee:
    name: str
    dept: str
    salary: int

emps = [
    Employee("Ravi", "IT", 50000),
    Employee("Amit", "HR", 40000),
    Employee("Neha", "IT", 70000),
]

print([e.name for e in sorted(emps, key=attrgetter("salary"), reverse=True)])
# Output: ['Neha', 'Ravi', 'Amit']

print([e.name for e in sorted(emps, key=attrgetter("dept", "name"))])
# Output: ['Amit', 'Neha', 'Ravi']

print(max(emps, key=attrgetter("salary")).name)      # Output: Neha

# Group by department
from collections import defaultdict
by_dept = defaultdict(list)
for e in emps:
    by_dept[e.dept].append(e.name)
print(dict(by_dept))                                  # Output: {'IT': ['Ravi', 'Neha'], 'HR': ['Amit']}


# ------------------------------------------------------------
# 9. Machine Coding / LLD Round (Bank Account)
# ------------------------------------------------------------
# Design questions (Parking Lot, Library, ATM, BookMyShow) me models dataclass se banao:
# validation __post_init__ me, history default_factory se.

from dataclasses import dataclass, field

@dataclass
class BankAccount:
    owner: str
    balance: float = 0.0
    history: list = field(default_factory=list, repr=False)

    def __post_init__(self):
        if self.balance < 0:
            raise ValueError("Balance negative nahi ho sakta")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount positive hona chahiye")
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        self.history.append(("withdraw", amount))

acc = BankAccount("Ravi", 1000)
acc.deposit(500)
acc.withdraw(300)
print(acc)                      # Output: BankAccount(owner='Ravi', balance=1200)
print(acc.history)              # Output: [('deposit', 500), ('withdraw', 300)]

try:
    acc.withdraw(5000)
except ValueError as e:
    print("Error:", e)          # Output: Error: Insufficient balance


# ------------------------------------------------------------
# 10. Dataclass to JSON (API / Config Handling)
# ------------------------------------------------------------

import json
from dataclasses import dataclass, asdict

@dataclass
class Product:
    id: int
    name: str
    tags: list

pr = Product(1, "Pen", ["office", "blue"])
text = json.dumps(asdict(pr))
print(text)                                 # Output: {"id": 1, "name": "Pen", "tags": ["office", "blue"]}

data = json.loads(text)
print(Product(**data))                      # Output: Product(id=1, name='Pen', tags=['office', 'blue'])


# ============================================================
# Time / Space Notes
# ============================================================

# Object banana, field access          -> O(1)
# __eq__, order comparison             -> O(number of fields)
# asdict / astuple                     -> O(size), deep copy karta hai (bade nested data pe dhyan)
# slots=True                           -> Kam memory (jab lakhon objects ho)
# eq=True nodes ki == comparison       -> Poori chain / tree tak recursive (O(n))

'''
# ============================================================
# Quick Comparison
# ============================================================

  @dataclass                 -> __init__, __repr__, __eq__ auto
  @dataclass(order=True)     -> <, <=, >, >= bhi (fields ke order me)
  @dataclass(frozen=True)    -> Immutable + hashable (set / dict key)
  @dataclass(eq=False)       -> Identity compare, normal hash (Node classes ke liye)
  @dataclass(slots=True)     -> Kam memory, naye attribute nahi
  @dataclass(kw_only=True)   -> Sirf keyword arguments

  field(default_factory=list)  -> Mutable default (list, dict, set)
  field(init=False)            -> __init__ me nahi, baad me set hoga
  field(repr=False)            -> print me nahi dikhega
  field(compare=False)         -> == aur order me ginti me nahi

  hash rule:
    eq=True,  frozen=False  -> UNHASHABLE
    eq=True,  frozen=True   -> hashable
    eq=False                -> identity hash

  asdict    -> dict (nested bhi, deep copy)
  astuple   -> tuple
  replace   -> Kuch fields badal ke nayi copy
  fields    -> Fields ki list

# ============================================================
# Most Important dataclasses Use-Cases
# ============================================================

                       dataclasses
                            |
       +--------------------+--------------------+
       |                    |                    |
   frozen=True          order=True           eq=False
       |                    |                    |
  Hashable key         heapq / sorted       Node classes
  (visited set,        Dijkstra, Jobs       (ListNode,
   memo key)           Intervals             TreeNode)
       |                    |                    |
  Grid BFS            Priority Queue        Cycle detection

# ============================================================
# Quick Revision
# ============================================================

  Fields    -> Class me "name: type" likho
  Default   -> name: type = value  (non-default pehle, default baad me)
  Mutable   -> field(default_factory=list)
  Validate  -> __post_init__
  Immutable -> frozen=True
  Sort      -> order=True
  Convert   -> asdict / astuple
  Copy      -> replace(obj, field=value)
  Hint      -> Type hints enforce nahi hote

# ============================================================
# Interview Golden Rules
# ============================================================

  1. Mutable default (list / dict) -> field(default_factory=...)
  2. Set / dict key banana ho -> frozen=True (hashable chahiye)
  3. heapq me dataclass daalna ho -> order=True, aur comparable na hone wale field pe compare=False
  4. Linked list / Tree / Graph Node -> eq=False (identity + hashable + fast)
  5. Same priority tie-break -> counter field (itertools.count) rakho
  6. State immutable rakhna ho -> frozen=True + replace()
  7. Validation / derived field -> __post_init__
  8. Parent me default aur child me non-default -> kw_only=True
  9. Lakhon objects (memory kam) -> slots=True
  10. Simple immutable pair + unpacking -> namedtuple behtar ho sakta hai

# ============================================================
# Common Mistakes
# ============================================================

  items: list = []             -> ValueError, default_factory use karo
  x: int = 0 ke baad y: int    -> TypeError, non-default pehle aana chahiye
  set of dataclass (eq=True)   -> unhashable type, frozen=True ya eq=False lagao
  p.x = 5 (frozen=True)        -> FrozenInstanceError
  Point(1, 2) < Point(3, 4)    -> TypeError agar order=True nahi
  Point(1, 2) == (1, 2)        -> False (alag class / type)
  x, y = Point(1, 2)           -> TypeError, astuple(p) use karo
  Point("a", "b")              -> Error nahi aata, type hints enforce nahi hote
  sp.z = 5 (slots=True)        -> AttributeError
  Node (eq=True) comparison    -> Poori chain compare hoti hai, RecursionError ka risk
  ClassVar / un-annotated var  -> Field nahi banta
  asdict(huge nested object)   -> Deep copy, slow ho sakta hai

# ============================================================
# Easy Memory Trick
# ============================================================

  @dataclass      -> "DATA wali class, boilerplate auto"
  default_factory -> "FACTORY = har object ko nayi list banake deti hai"
  frozen          -> "FROZEN = jam gaya, badal nahi sakta, hashable"
  order           -> "ORDER = sort kar sakte ho"
  eq=False        -> "Node ke liye, identity se kaam chalao"
  replace         -> "REPLACE = purana safe, naya copy"
  post_init       -> "POST = baad me, validation yahan"

'''
