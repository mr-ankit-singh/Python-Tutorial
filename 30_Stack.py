# DSA: Stack (Deep Dive) - Initialization, Implementation, Use Cases, Important Questions

# Stack ek LINEAR data structure hai jo LIFO (Last In First Out)
# principle follow karta hai - matlab jo element SABSE LAST me
# add hua, wahi SABSE PEHLE nikalega.
#
# Real-life example: Plates ka stack - jo plate sabse upar (last)
# rakhi gayi, wahi sabse pehle uthai jayegi.


# ============================================================
# PART 1: Stack Kya Hai? (Concept)
# ============================================================

#   Push karte waqt (top pe add hota hai):
#
#   |     |
#   |  30 |  <- TOP (sabse last me aaya, sabse pehle nikalega)
#   |  20 |
#   |  10 |
#   -------

# Core Operations:
# 1. push(item)  -> Stack ke TOP pe element add karna
# 2. pop()       -> Stack ke TOP se element remove karna
# 3. peek()/top()-> TOP element dekhna (bina remove kiye)
# 4. is_empty()  -> Stack khali hai ya nahi check karna
# 5. size()      -> Stack me kitne elements hain


# ============================================================
# PART 2: Stack Initialize/Implement Karne Ke SABHI Tarike
# ============================================================

# ---- TARIKA 1: Python List se (SABSE COMMON tarika) ----
# append() = push, pop() = pop -> dono O(1) hote hain LIST ke END pe

stack = []
stack.append(10)   # push
stack.append(20)
stack.append(30)
print(stack)        # Output: [10, 20, 30]

print(stack.pop())  # Output: 30 (LIFO - last aaya wahi pehle gaya)
print(stack)         # Output: [10, 20]

print(stack[-1])    # peek - Output: 20 (bina remove kiye top dekhna)

print(len(stack) == 0)   # is_empty check - Output: False


# NOTE: List ka pop(0) ya insert(0, x) mat use karna Stack ke liye,
# kyunki wo O(n) hote hain. Hamesha END (append/pop) use karo - O(1)


# ---- TARIKA 2: collections.deque se (RECOMMENDED - fast hai dono taraf se) ----

from collections import deque

stack2 = deque()
stack2.append(10)   # push
stack2.append(20)
stack2.append(30)
print(stack2)         # Output: deque([10, 20, 30])

print(stack2.pop())   # Output: 30
print(stack2)          # Output: deque([10, 20])

# deque list se BEHTAR hai stack ke liye kyunki iske append/pop
# operations GUARANTEED O(1) hote hain (list me kabhi kabhi
# resize hone pe thoda overhead aa sakta hai, deque me nahi)


# ---- TARIKA 3: queue.LifoQueue se (Thread-safe stack) ----

import queue

stack3 = queue.LifoQueue()
stack3.put(10)
stack3.put(20)
stack3.put(30)
print(stack3.get())   # Output: 30

# Ye multi-threading environments me safe hai, lekin normal
# single-threaded DSA problems ke liye ISKA use nahi karte
# (thoda slow hota hai locking overhead ki wajah se)


# ---- TARIKA 4: Custom Class se (Linked List based Stack - Interview Style) ----

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self._size = 0

    def push(self, data):
        # O(1) - beginning me insert karna
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    def pop(self):
        # O(1)
        if self.is_empty():
            raise IndexError("Stack is empty")
        popped_data = self.top.data
        self.top = self.top.next
        self._size -= 1
        return popped_data

    def peek(self):
        # O(1)
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.top.data

    def is_empty(self):
        return self.top is None

    def size(self):
        return self._size

    def display(self):
        elements = []
        current = self.top
        while current:
            elements.append(str(current.data))
            current = current.next
        print("Top -> " + " -> ".join(elements) if elements else "Stack is empty")


s = Stack()
s.push(10)
s.push(20)
s.push(30)
s.display()          # Output: Top -> 30 -> 20 -> 10
print(s.pop())         # Output: 30
print(s.peek())        # Output: 20
print(s.size())        # Output: 2
print(s.is_empty())    # Output: False


# ---- TARIKA 5: Custom Class se (Python List based Stack - Array Style) ----

class ArrayStack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

astack = ArrayStack()
astack.push(1)
astack.push(2)
print(astack.pop())   # Output: 2
print(astack.peek())  # Output: 1


# ============================================================
# PART 3: List vs Deque vs Custom Class vs LifoQueue - Kab Kya Use Karein
# ============================================================

# Python list          -> Chhote programs, quick problem solving (competitive coding)
# collections.deque    -> BEST choice normal DSA problems ke liye (fast, safe)
# Custom class (LL)     -> Interview me "implement your own stack" pucha jaye tab
# queue.LifoQueue       -> Multi-threading environment me


# ============================================================
# PART 4: Time Complexity Table
# ============================================================

# Operation      Time Complexity
# -----------------------------
# push()            O(1)
# pop()             O(1)
# peek()/top()      O(1)
# is_empty()        O(1)
# search (in worst) O(n)


# ============================================================
# PART 5: Use Cases (Kab Stack Use Karein)
# ============================================================

# - Function Call Management (Call Stack - recursion internally isi se chalta hai)
# - Undo/Redo functionality (text editors)
# - Browser BACK button (history stack)
# - Expression Evaluation (Infix to Postfix conversion, Calculator apps)
# - Balanced Parentheses/Brackets checking
# - Backtracking algorithms (maze solving, N-Queens)
# - DFS (Depth First Search) - iterative version me explicit stack use hota hai
# - Syntax parsing (compilers)


# ============================================================
# PART 6: Important Interview Questions (with code)
# ============================================================

# Q1: Balanced Parentheses Check (SABSE COMMON QUESTION)
def is_balanced(expression):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for char in expression:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack.pop() != pairs[char]:
                return False
    return len(stack) == 0

print(is_balanced("{[()]}"))    # Output: True
print(is_balanced("{[(])}"))    # Output: False
print(is_balanced("((("))       # Output: False


# Q2: Reverse a String using Stack
def reverse_string(s):
    stack = list(s)
    reversed_str = ""
    while stack:
        reversed_str += stack.pop()
    return reversed_str

print(reverse_string("Hello"))   # Output: olleH


# Q3: Evaluate Postfix Expression
def evaluate_postfix(expression):
    stack = []
    for char in expression.split():
        if char.isdigit():
            stack.append(int(char))
        else:
            b = stack.pop()
            a = stack.pop()
            if char == '+':
                stack.append(a + b)
            elif char == '-':
                stack.append(a - b)
            elif char == '*':
                stack.append(a * b)
            elif char == '/':
                stack.append(a / b)
    return stack.pop()

print(evaluate_postfix("2 3 1 * + 9 -"))   # Output: -4.0
# Explanation: 3*1=3, 2+3=5, 5-9=-4


# Q4: Next Greater Element (Monotonic Stack - VERY IMPORTANT PATTERN)
def next_greater_element(arr):
    result = [-1] * len(arr)
    stack = []   # indices store karega

    for i in range(len(arr)):
        while stack and arr[stack[-1]] < arr[i]:
            index = stack.pop()
            result[index] = arr[i]
        stack.append(i)

    return result

print(next_greater_element([4, 5, 2, 25]))   # Output: [5, 25, 25, -1]


# Q5: Min Stack - Stack jo O(1) me MINIMUM element bhi bata sake
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []   # Har step ka "current minimum" track karta hai

    def push(self, value):
        self.stack.append(value)
        if not self.min_stack or value <= self.min_stack[-1]:
            self.min_stack.append(value)
        else:
            self.min_stack.append(self.min_stack[-1])

    def pop(self):
        self.min_stack.pop()
        return self.stack.pop()

    def get_min(self):
        return self.min_stack[-1]

ms = MinStack()
ms.push(5)
ms.push(2)
ms.push(8)
ms.push(1)
print(ms.get_min())   # Output: 1
ms.pop()
print(ms.get_min())   # Output: 2


# Q6: Sort a Stack using ONLY another Stack (no arrays/loops trick)
def sort_stack(stack):
    temp_stack = []
    while stack:
        temp = stack.pop()
        while temp_stack and temp_stack[-1] > temp:
            stack.append(temp_stack.pop())
        temp_stack.append(temp)
    return temp_stack

print(sort_stack([34, 3, 31, 98, 92, 23]))   # Output: [3, 23, 31, 34, 92, 98]


# Q7: Implement Queue using Two Stacks (Very Common Interview Question)
class QueueUsingStacks:
    def __init__(self):
        self.stack1 = []   # enqueue ke liye
        self.stack2 = []   # dequeue ke liye

    def enqueue(self, item):
        self.stack1.append(item)

    def dequeue(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        if not self.stack2:
            raise IndexError("Queue is empty")
        return self.stack2.pop()

q = QueueUsingStacks()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
print(q.dequeue())   # Output: 1 (FIFO order maintain hua Stack se)
print(q.dequeue())   # Output: 2


# Q8: Infix to Postfix Conversion
def infix_to_postfix(expression):
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    stack = []
    result = []

    for char in expression:
        if char.isalnum():
            result.append(char)
        elif char == '(':
            stack.append(char)
        elif char == ')':
            while stack and stack[-1] != '(':
                result.append(stack.pop())
            stack.pop()   # '(' ko hata do
        else:
            while stack and stack[-1] != '(' and precedence.get(stack[-1], 0) >= precedence.get(char, 0):
                result.append(stack.pop())
            stack.append(char)

    while stack:
        result.append(stack.pop())

    return "".join(result)

print(infix_to_postfix("A+B*C"))   # Output: ABC*+


# Q9: Largest Rectangle in Histogram (Advanced Monotonic Stack Problem)
def largest_rectangle_area(heights):
    stack = []
    max_area = 0
    heights.append(0)   # sentinel value, taaki end me sab pop ho jaye

    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)

    return max_area

print(largest_rectangle_area([2, 1, 5, 6, 2, 3]))   # Output: 10


# ============================================================
# PART 7: IMPORTANT POINTS - Mistakes/Gotchas to Remember
# ============================================================

# POINT 1: Python list ka pop(0) O(n) hai - Stack me hamesha
#          pop() (bina index ke, jo LAST element deta hai) use karo

# POINT 2: Stack me se pop() ya peek() karne se PEHLE hamesha
#          is_empty() CHECK karo, warna IndexError aayega EMPTY stack pe

# POINT 3: collections.deque list se BEHTAR performance deta hai
#          Stack ke liye (guaranteed O(1) both ends)

# POINT 4: "Monotonic Stack" pattern (Next Greater Element, Histogram)
#          BAHUT COMMON interview pattern hai - is pattern ko
#          acche se samajh lo, kai problems isi se solve hoti hain

# POINT 5: Recursion internally STACK use karta hai (Call Stack) -
#          isliye deep recursion "Stack Overflow" error de sakti hai

# POINT 6: Balanced Parentheses check karte waqt CLOSING bracket
#          aane pe stack EMPTY hai to turant False return karo
#          (warna stack.pop() empty stack pe ERROR dega)


# ============================================================
# Quick Revision
# ============================================================

# Stack
#     -> LIFO (Last In First Out) data structure
#
# Operations
#     -> push, pop, peek, is_empty, size (sab O(1))
#
# Best Implementation
#     -> collections.deque (fast) ya list (simple cases)
#
# Common Patterns
#     -> Balanced Parentheses, Monotonic Stack (Next Greater Element),
#        Postfix Evaluation, Queue using 2 Stacks


# ============================================================
# Easy Memory Trick
# ============================================================

# Stack           -> "LAST IN, FIRST OUT (LIFO)"
# push/pop         -> "ADD/REMOVE FROM TOP ONLY"
# Balanced Brackets -> "MATCH AND POP"
# Monotonic Stack   -> "NEXT GREATER/SMALLER PATTERN"
# Call Stack        -> "RECURSION USES STACK INTERNALLY"
