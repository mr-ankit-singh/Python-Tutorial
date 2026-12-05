# Python queue Module

# queue is a built-in Python module.
# It provides thread-safe queue implementations,
# mainly used in multi-threading / producer-consumer problems.
#
# Note: "collections.deque" bhi queue ki tarah use hota hai,
# lekin "queue" module especially thread-safe hota hai,
# isliye multi-threading me zyada use hota hai.


'''
# Important Classes in queue Module

  1. Queue          -> FIFO (First In First Out) queue
  2. LifoQueue      -> LIFO (Last In First Out) queue - Stack ki tarah
  3. PriorityQueue  -> Priority ke basis pe elements nikalta hai

# Common Methods (Queue, LifoQueue, PriorityQueue) - sabme same hote hain

  put(item)   -> Element add karta hai
  get()       -> Element remove karke return karta hai
  qsize()     -> Queue me kitne elements hain
  empty()     -> Queue khaali hai ya nahi (True/False)
  full()      -> Queue full hai ya nahi (True/False)
'''


# 1. Queue (FIFO)
# FIFO ka matlab: First In First Out
# Jo element pehle add hua wahi pehle nikalega.
# Useful in:
# - Task scheduling
# - Producer-Consumer problems
# - BFS (Breadth First Search)
# - Multi-threading

import queue
q = queue.Queue()

q.put(10)
q.put(20)
q.put(30)

print(q.get())   # Output: 10
print(q.get())   # Output: 20
print(q.get())   # Output: 30


# qsize(), empty(), full()

import queue
q = queue.Queue(maxsize=3)

q.put("Ankit")
q.put("Rahul")

print(q.qsize())   # Output: 2
print(q.empty())   # Output: False
print(q.full())    # Output: False

q.put("Aman")
print(q.full())    # Output: True (maxsize 3 fill ho gaya)


# Example: Simple Queue System (Customer Service)

import queue
customers = queue.Queue()

customers.put("Customer 1")
customers.put("Customer 2")
customers.put("Customer 3")

while not customers.empty():
    print("Serving:", customers.get())

# Output:
# Serving: Customer 1
# Serving: Customer 2
# Serving: Customer 3


# ============================================================
# 2. LifoQueue (LIFO - Stack)
# ============================================================

# LIFO ka matlab: Last In First Out
# Jo element sabse last me add hua wahi pehle nikalega.
# Bilkul Stack ki tarah kaam karta hai.
# Useful in:
# - Undo/Redo operations
# - Backtracking
# - Function call stack

import queue
stack = queue.LifoQueue()

stack.put(10)
stack.put(20)
stack.put(30)

print(stack.get())   # Output: 30
print(stack.get())   # Output: 20
print(stack.get())   # Output: 10


# Example: Browser Back Button (Undo History)

import queue
history = queue.LifoQueue()

history.put("Page 1")
history.put("Page 2")
history.put("Page 3")

print("Current Page:", history.get())   # Output: Page 3
print("Previous Page:", history.get())  # Output: Page 2


# ============================================================
# 3. PriorityQueue
# ============================================================

# PriorityQueue elements ko unki priority ke hisaab se return karta hai.
# Sabse chhota value/priority wala element pehle nikalta hai.
# Internally heapq ka use hota hai.
# Useful in:
# - Task scheduling (urgent tasks pehle)
# - Dijkstra's algorithm
# - Job scheduling systems

import queue
pq = queue.PriorityQueue()

pq.put(3)
pq.put(1)
pq.put(2)

print(pq.get())   # Output: 1
print(pq.get())   # Output: 2
print(pq.get())   # Output: 3


# PriorityQueue with Tuples (priority, item)
# Tuple ka pehla element priority hota hai.

import queue
tasks = queue.PriorityQueue()

tasks.put((3, "Write report"))
tasks.put((1, "Fix urgent bug"))
tasks.put((2, "Reply to email"))

while not tasks.empty():
    priority, task = tasks.get()
    print(priority, "->", task)

# Output:
# 1 -> Fix urgent bug
# 2 -> Reply to email
# 3 -> Write report


# ============================================================
# queue module vs collections.deque
# ============================================================

# queue.Queue
#   -> Thread-safe (multi-threading ke liye safe)
#   -> Thoda slow (locking overhead ki wajah se)
#   -> put()/get() methods use hote hain
#
# collections.deque
#   -> Thread-safe nahi hai (by default)
#   -> Fast hai, single-threaded programs ke liye best
#   -> append()/popleft() methods use hote hain
#
# Simple rule:
# - Agar multi-threading me kaam kar rahe ho -> queue.Queue use karo
# - Agar normal DSA/single-thread problem hai -> collections.deque use karo


# ============================================================
# Real Example: Producer-Consumer using Queue and Threading
# ============================================================

import queue
import threading
import time

q = queue.Queue()

def producer():
    for i in range(5):
        print("Producing:", i)
        q.put(i)
        time.sleep(0.1)

def consumer():
    for _ in range(5):
        item = q.get()
        print("Consuming:", item)
        q.task_done()

t1 = threading.Thread(target=producer)
t2 = threading.Thread(target=consumer)

t1.start()
t2.start()

t1.join()
t2.join()

# Output (order thoda vary ho sakta hai timing ki wajah se):
# Producing: 0
# Consuming: 0
# Producing: 1
# Consuming: 1
# ...

'''
# ============================================================
# Quick Comparison
# ============================================================

  Queue         -> FIFO, jo pehle aaya wahi pehle jaayega
  LifoQueue     -> LIFO, jo last me aaya wahi pehle jaayega (Stack)
  PriorityQueue -> Sabse chhoti priority wala element pehle jaayega

# ============================================================
# Most Important queue Use-Cases
# ============================================================

                      queue
                        |
         +--------------+---------------+
         |               |              |
      Queue          LifoQueue      PriorityQueue
         |               |              |
    Task/Job         Undo/Redo      Scheduling
    Scheduling       Backtracking   Dijkstra's Algo

# ============================================================
# Quick Revision
# ============================================================

  Queue         -> FIFO, thread-safe queue
  LifoQueue     -> LIFO, thread-safe stack
  PriorityQueue -> Priority ke basis pe elements nikalta hai
  put() / get() -> Add / remove element

# ============================================================
# Easy Memory Trick
# ============================================================

  Queue          -> "FIRST IN FIRST OUT"
  LifoQueue      -> "LAST IN FIRST OUT"
  PriorityQueue  -> "SMALLEST PRIORITY FIRST"

'''