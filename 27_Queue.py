# DSA: Queue (Deep Dive) - Initialization, Implementation, Use Cases, Important Questions

# Queue ek LINEAR data structure hai jo FIFO (First In First Out)
# principle follow karta hai - matlab jo element SABSE PEHLE add
# hua, wahi SABSE PEHLE nikalega.
#
# Real-life example: Ticket counter ki line - jo pehle line me
# laga, uski ticket pehle banegi.


# ============================================================
# PART 1: Queue Kya Hai? (Concept)
# ============================================================

#   FRONT                                    REAR
#   |                                          |
#   [10] -> [20] -> [30] -> [40]
#   (pehle nikalega)              (sabse last me aaya)

# Core Operations:
# 1. enqueue(item)  -> REAR (end) me element add karna
# 2. dequeue()      -> FRONT (start) se element remove karna
# 3. peek()/front()  -> FRONT element dekhna (bina remove kiye)
# 4. is_empty()      -> Queue khali hai ya nahi
# 5. size()          -> Queue me kitne elements hain


# ============================================================
# PART 2: Queue Initialize/Implement Karne Ke SABHI Tarike
# ============================================================

# ---- TARIKA 1: Python List se (GALAT/SLOW tarika - samajhne ke liye) ----

queue_list = []
queue_list.append(10)   # enqueue - O(1)
queue_list.append(20)
queue_list.append(30)
print(queue_list)          # Output: [10, 20, 30]

print(queue_list.pop(0))   # dequeue - Output: 10
print(queue_list)           # Output: [20, 30]

# PROBLEM: list.pop(0) O(n) hai! Kyunki front se remove karne ke
# baad SAARE baaki elements ek position SHIFT karne padte hain.
# Isliye List ko Queue ke liye directly use karna INEFFICIENT hai.


# ---- TARIKA 2: collections.deque se (RECOMMENDED - BEST tarika) ----

from collections import deque

queue2 = deque()
queue2.append(10)        # enqueue - O(1)
queue2.append(20)
queue2.append(30)
print(queue2)              # Output: deque([10, 20, 30])

print(queue2.popleft())   # dequeue - O(1) - Output: 10
print(queue2)               # Output: deque([20, 30])

# deque DOUBLY LINKED LIST jaisa internally kaam karta hai,
# isliye DONO ends (append/appendleft, pop/popleft) O(1) hote hain.
# YE SABSE ACCHA CHOICE hai Queue implement karne ke liye Python me.


# ---- TARIKA 3: queue.Queue se (Thread-safe queue - multi-threading ke liye) ----

import queue

q3 = queue.Queue()
q3.put(10)
q3.put(20)
q3.put(30)
print(q3.get())   # Output: 10 (FIFO)

# Multi-threading/producer-consumer problems me use hota hai.
# Normal single-threaded DSA problems ke liye deque hi better hai.


# ---- TARIKA 4: Custom Class se (Linked List based Queue - Interview Style) ----

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.front_node = None
        self.rear_node = None
        self._size = 0

    def enqueue(self, data):
        # O(1) - rear pointer ki wajah se
        new_node = Node(data)
        if self.rear_node is None:
            self.front_node = self.rear_node = new_node
        else:
            self.rear_node.next = new_node
            self.rear_node = new_node
        self._size += 1

    def dequeue(self):
        # O(1)
        if self.is_empty():
            raise IndexError("Queue is empty")
        removed_data = self.front_node.data
        self.front_node = self.front_node.next
        if self.front_node is None:
            self.rear_node = None    # queue ab poori khali ho gayi
        self._size -= 1
        return removed_data

    def peek(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.front_node.data

    def is_empty(self):
        return self.front_node is None

    def size(self):
        return self._size

    def display(self):
        elements = []
        current = self.front_node
        while current:
            elements.append(str(current.data))
            current = current.next
        print("Front -> " + " -> ".join(elements) + " -> Rear" if elements else "Queue is empty")


q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()          # Output: Front -> 10 -> 20 -> 30 -> Rear
print(q.dequeue())    # Output: 10
print(q.peek())       # Output: 20
print(q.size())       # Output: 2


# ---- TARIKA 5: Circular Queue using Fixed-size Array (IMPORTANT for interviews) ----

# Circular Queue me hum FIXED size ka array use karte hain,
# aur "front"/"rear" ko MOD (%) operator se wrap-around karte hain,
# taaki array ke END ke baad wapas SHURU se use ho sake (space waste na ho).

class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1

    def enqueue(self, data):
        if (self.rear + 1) % self.capacity == self.front:
            print("Queue is FULL")
            return
        if self.front == -1:
            self.front = 0
        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = data

    def dequeue(self):
        if self.front == -1:
            print("Queue is EMPTY")
            return None
        data = self.queue[self.front]
        if self.front == self.rear:
            self.front = self.rear = -1    # last element tha, reset kar do
        else:
            self.front = (self.front + 1) % self.capacity
        return data

    def display(self):
        if self.front == -1:
            print("Queue is EMPTY")
            return
        elements = []
        i = self.front
        while True:
            elements.append(str(self.queue[i]))
            if i == self.rear:
                break
            i = (i + 1) % self.capacity
        print(" -> ".join(elements))

cq = CircularQueue(5)
cq.enqueue(1)
cq.enqueue(2)
cq.enqueue(3)
cq.display()      # Output: 1 -> 2 -> 3
cq.dequeue()
cq.enqueue(4)
cq.enqueue(5)
cq.enqueue(6)     # Yaha wrap-around hoga (index 0 reuse hoga)
cq.display()      # Output: 2 -> 3 -> 4 -> 5 -> 6


# ============================================================
# PART 3: Types of Queue - Quick Overview
# ============================================================

# 1. Simple Queue     -> Normal FIFO queue (upar dikhaya)
# 2. Circular Queue    -> Fixed array, wrap-around se space reuse hota hai
# 3. Priority Queue    -> Elements priority ke basis pe nikalte hain (heapq use hota hai)
# 4. Deque (Double-Ended Queue) -> Dono ends se insert/delete ho sakta hai


# Priority Queue Example (using heapq - already padha hua module)

import heapq

pq = []
heapq.heappush(pq, (2, "Medium priority task"))
heapq.heappush(pq, (1, "High priority task"))
heapq.heappush(pq, (3, "Low priority task"))

while pq:
    priority, task = heapq.heappop(pq)
    print(f"{priority} -> {task}")

# Output:
# 1 -> High priority task
# 2 -> Medium priority task
# 3 -> Low priority task


# Deque Example (dono ends se operations)

from collections import deque

dq = deque([1, 2, 3])
dq.append(4)        # Rear se add
dq.appendleft(0)    # Front se add
print(dq)             # Output: deque([0, 1, 2, 3, 4])

dq.pop()             # Rear se remove
dq.popleft()         # Front se remove
print(dq)             # Output: deque([1, 2, 3])


# ============================================================
# PART 4: List vs Deque vs Custom Class vs Circular Queue
# ============================================================

# Python list           -> AVOID karo Queue ke liye (pop(0) slow hai - O(n))
# collections.deque     -> BEST choice normal Queue ke liye (O(1) both ends)
# Custom class (LL)      -> Interview me "implement your own queue" pucha jaye tab
# Circular Queue (Array) -> Jab FIXED memory/size constraint ho (embedded systems, buffers)
# queue.Queue            -> Multi-threading environment me
# heapq (Priority Queue) -> Jab priority ke basis pe nikalna ho


# ============================================================
# PART 5: Time Complexity Table
# ============================================================

# Operation            List (WRONG way)   Deque (RIGHT way)
# --------------------------------------------------------
# enqueue (append)          O(1)               O(1)
# dequeue (pop(0)/popleft)  O(n)               O(1)
# peek                       O(1)               O(1)
# is_empty                   O(1)               O(1)


# ============================================================
# PART 6: Use Cases (Kab Queue Use Karein)
# ============================================================

# - Task Scheduling (CPU scheduling, printer queue, job scheduling)
# - BFS (Breadth First Search) - Graph/Tree traversal me queue zaroori hai
# - Handling requests in Web Servers (jo pehle request aayi wo pehle process ho)
# - Order processing systems (jo order pehle aaya wo pehle deliver ho)
# - Buffering (data streaming, IO buffers)
# - Call Center systems (jo customer pehle call kare, usko pehle attend karo)
# - Round Robin Scheduling (Circular Queue)


# ============================================================
# PART 7: Important Interview Questions (with code)
# ============================================================

# Q1: Implement Stack using Two Queues (Common Interview Question)
from collections import deque

class StackUsingQueues:
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, data):
        self.q2.append(data)
        while self.q1:
            self.q2.append(self.q1.popleft())
        self.q1, self.q2 = self.q2, self.q1   # swap kar diya

    def pop(self):
        if not self.q1:
            raise IndexError("Stack is empty")
        return self.q1.popleft()

s = StackUsingQueues()
s.push(1)
s.push(2)
s.push(3)
print(s.pop())   # Output: 3 (LIFO order maintain hua Queue se)
print(s.pop())   # Output: 2


# Q2: Generate Binary Numbers from 1 to N using Queue
def generate_binary_numbers(n):
    result = []
    q = deque()
    q.append("1")
    for _ in range(n):
        front = q.popleft()
        result.append(front)
        q.append(front + "0")
        q.append(front + "1")
    return result

print(generate_binary_numbers(5))
# Output: ['1', '10', '11', '100', '101']


# Q3: First Non-Repeating Character in a Stream (using Queue)
def first_non_repeating(stream):
    from collections import deque, OrderedDict
    q = deque()
    freq = {}
    result = []

    for char in stream:
        freq[char] = freq.get(char, 0) + 1
        q.append(char)
        while q and freq[q[0]] > 1:
            q.popleft()
        result.append(q[0] if q else -1)

    return result

print(first_non_repeating("aabc"))
# Output: ['a', -1, -1, 'b']


# Q4: BFS Traversal of a Graph (Queue ka SABSE COMMON use-case)
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order

graph = {
    1: [2, 3],
    2: [1, 4],
    3: [1, 4],
    4: [2, 3]
}
print(bfs(graph, 1))   # Output: [1, 2, 3, 4]


# Q5: Sliding Window Maximum (Deque-based Monotonic Queue - IMPORTANT PATTERN)
def sliding_window_maximum(arr, k):
    dq = deque()   # indices store karega
    result = []

    for i in range(len(arr)):
        # Window se bahar wale index nikaal do
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        # Chhote elements ko piche se hata do (wo kabhi max nahi ban sakte)
        while dq and arr[dq[-1]] < arr[i]:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(arr[dq[0]])

    return result

print(sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3))
# Output: [3, 3, 5, 5, 6, 7]


# Q6: Reverse First K elements of a Queue
def reverse_first_k(q, k):
    stack = []
    for _ in range(k):
        stack.append(q.popleft())
    while stack:
        q.append(stack.pop())
    for _ in range(len(q) - k):
        q.append(q.popleft())
    return q

queue_test = deque([1, 2, 3, 4, 5])
print(reverse_first_k(queue_test, 3))   # Output: deque([3, 2, 1, 4, 5])


# Q7: Rotten Oranges Problem (Multi-source BFS - Queue based)
def oranges_rotting(grid):
    rows, cols = len(grid), len(grid[0])
    q = deque()
    fresh_count = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                q.append((r, c, 0))
            elif grid[r][c] == 1:
                fresh_count += 1

    minutes = 0
    directions = [(-1,0),(1,0),(0,-1),(0,1)]

    while q:
        r, c, time_taken = q.popleft()
        minutes = max(minutes, time_taken)
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh_count -= 1
                q.append((nr, nc, time_taken + 1))

    return minutes if fresh_count == 0 else -1

grid = [[2,1,1],[1,1,0],[0,1,1]]
print(oranges_rotting(grid))   # Output: 4


# ============================================================
# PART 8: IMPORTANT POINTS - Mistakes/Gotchas to Remember
# ============================================================

# POINT 1: KABHI BHI list.pop(0) use mat karo Queue ke liye - O(n) hai!
#          Hamesha collections.deque use karo (popleft() O(1) hai)

# POINT 2: BFS me Queue ZAROORI hai (DFS me Stack use hota hai) -
#          Interview me ye difference bahut pucha jata hai

# POINT 3: Circular Queue me "front == rear" ka matlab do situations
#          ho sakti hain: Queue EMPTY hai YA Queue FULL hai -
#          isliye alag flag/count use karna padta hai (ya front=-1 trick)

# POINT 4: Sliding Window Maximum jaisi problems me Deque ek
#          "Monotonic Queue" ki tarah use hota hai - front me hamesha
#          current window ka MAXIMUM rehta hai

# POINT 5: Priority Queue (heapq) me index[0] SABSE CHHOTA element hota hai
#          (Min-Heap by default) - Max-Heap ke liye negative trick yaad rakho

# POINT 6: Queue se element nikalne se PEHLE hamesha is_empty() check karo


# ============================================================
# Quick Revision
# ============================================================

# Queue
#     -> FIFO (First In First Out) data structure
#
# Operations
#     -> enqueue (rear), dequeue (front), peek, is_empty, size
#
# Best Implementation
#     -> collections.deque (fast, O(1) dono taraf se)
#
# Types
#     -> Simple Queue, Circular Queue, Priority Queue, Deque
#
# Common Patterns
#     -> BFS Traversal, Sliding Window Maximum (Monotonic Deque),
#        Stack using 2 Queues, Multi-source BFS (Rotten Oranges type)


# ============================================================
# Easy Memory Trick
# ============================================================

# Queue            -> "FIRST IN, FIRST OUT (FIFO)"
# enqueue/dequeue   -> "ADD AT REAR, REMOVE FROM FRONT"
# BFS               -> "QUEUE BASED TRAVERSAL"
# DFS               -> "STACK BASED TRAVERSAL" (yaad rakhne ke liye compare karo)
# Circular Queue     -> "WRAP AROUND USING MOD"
# Sliding Window Max -> "MONOTONIC DEQUE PATTERN"
