# DSA: Linked List (Deep Dive) - Initialization, Implementation, Use Cases, Important Questions

# Linked List ek LINEAR data structure hai jisme elements
# ("Nodes") memory me CONTIGUOUS nahi hote (Array ke ulat).
# Har Node do parts rakhta hai:
# 1. DATA  -> Actual value
# 2. NEXT  -> Agle Node ka memory ADDRESS (reference/pointer)
#
# Python me Linked List built-in NAHI hota (jaise list/dict),
# isliye humein ise MANUALLY implement karna padta hai using classes.


# ============================================================
# PART 1: Linked List Kya Hai? (Concept + Memory)
# ============================================================

#   Node1            Node2            Node3
#  [10 | *]--------->[20 | *]--------->[30 | None]
#   data next          data next         data next

# - Har node next node ka ADDRESS store karta hai
# - Last node ka "next" hamesha None hota hai (list ka end batata hai)
# - List ka SHURUAAT "HEAD" pointer se pata chalta hai
# - Array jaisa RANDOM ACCESS (index se direct) NAHI hota -
#   Linked List me kisi element tak pahunchne ke liye SHURU se
#   TRAVERSE karna padta hai


# Array vs Linked List (Important Comparison)
# --------------------------------------------
# Array:
#   + Index se O(1) access
#   - Insert/Delete beginning/middle me O(n) (shifting)
#   - Fixed/costly resizing
#
# Linked List:
#   - Access O(n) (traverse karna padta hai)
#   + Insert/Delete at KNOWN position O(1) (agar pointer already ho)
#   + Dynamic size (memory jab chahiye tab allocate hoti hai)


# ============================================================
# PART 2: Types of Linked List
# ============================================================

# 1. Singly Linked List    -> Har node sirf AGLE node ko point karta hai
# 2. Doubly Linked List    -> Har node AGLE aur PICHLE dono ko point karta hai
# 3. Circular Linked List  -> Last node wapas HEAD ko point karta hai (loop)


# ============================================================
# PART 3: Node Class Banana (Sabki Foundation)
# ============================================================

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None    # Shuru me next kisi ko point nahi karta

# Manually nodes jodkar chhoti si linked list banana (concept samajhne ke liye)
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

node1.next = node2
node2.next = node3
# node3.next already None hai (last node)

# Manual traversal
current = node1
while current is not None:
    print(current.data, end=" -> ")
    current = current.next
print("None")

# Output: 10 -> 20 -> 30 -> None


# ============================================================
# PART 4: SINGLY LINKED LIST - Full Implementation
# ============================================================

class SinglyLinkedList:
    def __init__(self):
        self.head = None    # Empty list -> head None hota hai

    # ---- INITIALIZATION / CREATION KE TARIKE ----

    def append(self, data):
        # List ke END me insert karna - O(n) (kyunki traverse karna padta hai)
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def prepend(self, data):
        # List ke SHURU me insert karna - O(1)
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_position(self, data, position):
        # Kisi bhi specific position pe insert karna - O(n)
        if position == 0:
            self.prepend(data)
            return
        new_node = Node(data)
        current = self.head
        for _ in range(position - 1):
            if current is None:
                raise IndexError("Position out of range")
            current = current.next
        new_node.next = current.next
        current.next = new_node

    def from_list(self, values):
        # Python list se seedha Linked List bana dena (bulk creation)
        for value in values:
            self.append(value)

    # ---- DELETE OPERATIONS ----

    def delete_by_value(self, data):
        # O(n)
        if self.head is None:
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        current = self.head
        while current.next and current.next.data != data:
            current = current.next
        if current.next:
            current.next = current.next.next

    def delete_at_position(self, position):
        # O(n)
        if self.head is None:
            return
        if position == 0:
            self.head = self.head.next
            return
        current = self.head
        for _ in range(position - 1):
            if current.next is None:
                raise IndexError("Position out of range")
            current = current.next
        if current.next:
            current.next = current.next.next

    # ---- SEARCH / TRAVERSAL ----

    def search(self, data):
        # O(n)
        current = self.head
        position = 0
        while current:
            if current.data == data:
                return position
            current = current.next
            position += 1
        return -1

    def display(self):
        # O(n)
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) + " -> None")

    def length(self):
        # O(n)
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count


# Usage Example:
ll = SinglyLinkedList()
ll.from_list([10, 20, 30, 40])
ll.display()             # Output: 10 -> 20 -> 30 -> 40 -> None

ll.append(50)
ll.display()             # Output: 10 -> 20 -> 30 -> 40 -> 50 -> None

ll.prepend(5)
ll.display()             # Output: 5 -> 10 -> 20 -> 30 -> 40 -> 50 -> None

ll.insert_at_position(15, 2)
ll.display()             # Output: 5 -> 10 -> 15 -> 20 -> 30 -> 40 -> 50 -> None

ll.delete_by_value(15)
ll.display()             # Output: 5 -> 10 -> 20 -> 30 -> 40 -> 50 -> None

ll.delete_at_position(0)
ll.display()             # Output: 10 -> 20 -> 30 -> 40 -> 50 -> None

print(ll.search(30))     # Output: 2
print(ll.length())       # Output: 5


# ============================================================
# PART 5: DOUBLY LINKED LIST - Implementation
# ============================================================

class DNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None    # EXTRA: pichle node ko point karta hai

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None    # Tail rakhna se END me insert O(1) ho jata hai

    def append(self, data):
        # O(1) - kyunki tail ka reference already hai
        new_node = DNode(data)
        if self.head is None:
            self.head = self.tail = new_node
            return
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def prepend(self, data):
        # O(1)
        new_node = DNode(data)
        if self.head is None:
            self.head = self.tail = new_node
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def delete(self, data):
        current = self.head
        while current:
            if current.data == data:
                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next    # ye pehla node tha
                if current.next:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev    # ye last node tha
                return
            current = current.next

    def display_forward(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" <-> ".join(elements))

    def display_backward(self):
        # Doubly Linked List ka BIGGEST FAYDA - reverse traversal O(n) me easily
        elements = []
        current = self.tail
        while current:
            elements.append(str(current.data))
            current = current.prev
        print(" <-> ".join(elements))


dll = DoublyLinkedList()
dll.append(10)
dll.append(20)
dll.append(30)
dll.prepend(5)
dll.display_forward()     # Output: 5 <-> 10 <-> 20 <-> 30
dll.display_backward()    # Output: 30 <-> 20 <-> 10 <-> 5
dll.delete(20)
dll.display_forward()     # Output: 5 <-> 10 <-> 30


# ============================================================
# PART 6: CIRCULAR LINKED LIST - Implementation
# ============================================================

class CircularLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            new_node.next = self.head   # khud ko hi point karta hai (single node loop)
            return
        current = self.head
        while current.next != self.head:
            current = current.next
        current.next = new_node
        new_node.next = self.head       # LOOP wapas head pe

    def display(self, count=10):
        # count diya hai taaki infinite loop na ho jaye print karte waqt
        if self.head is None:
            print("Empty list")
            return
        current = self.head
        elements = []
        for _ in range(count):
            elements.append(str(current.data))
            current = current.next
            if current == self.head:
                break
        print(" -> ".join(elements) + " -> (back to head)")

cll = CircularLinkedList()
cll.append(10)
cll.append(20)
cll.append(30)
cll.display()   # Output: 10 -> 20 -> 30 -> (back to head)

# Use Case: Circular Linked List "Round Robin Scheduling" me use hoti hai
# (jaise CPU scheduling, multiplayer games me turn-by-turn system)


# ============================================================
# PART 7: Time Complexity Table (BAHUT IMPORTANT)
# ============================================================

# Operation                Singly LL      Doubly LL
# --------------------------------------------------
# Access by index            O(n)           O(n)
# Search                      O(n)           O(n)
# Insert at beginning         O(1)           O(1)
# Insert at end (no tail)     O(n)           O(1) [tail hai]
# Insert at end (with tail)   O(1)           O(1)
# Delete at beginning         O(1)           O(1)
# Delete at end                O(n)          O(1)
# Reverse traversal            NOT possible  O(n) possible


# ============================================================
# PART 8: Use Cases (Kab Linked List Use Karein)
# ============================================================

# - Jab bar-bar INSERT/DELETE karna ho beginning/middle me (Array me ye slow hai)
# - Jab data ka size PEHLE SE PATA na ho (dynamic memory allocation)
# - Implementing Stack, Queue (dono internally Linked List se ban sakte hain)
# - Undo/Redo functionality (Doubly Linked List)
# - Browser history (aage/peeche jaana - Doubly Linked List)
# - Music playlist (next/previous song - Doubly/Circular Linked List)
# - Round Robin CPU Scheduling (Circular Linked List)
# - Implementing Hash Table's "chaining" collision handling


# ============================================================
# PART 9: Important Interview Questions (with code)
# ============================================================

# Q1: Reverse a Singly Linked List (SABSE COMMON QUESTION)
def reverse_linked_list(head):
    prev = None
    current = head
    while current:
        next_node = current.next   # next ko yaad rakho pehle
        current.next = prev        # direction ulti karo
        prev = current             # prev ko aage badhao
        current = next_node        # current ko aage badhao
    return prev   # naya head

ll2 = SinglyLinkedList()
ll2.from_list([1, 2, 3, 4, 5])
ll2.head = reverse_linked_list(ll2.head)
ll2.display()   # Output: 5 -> 4 -> 3 -> 2 -> 1 -> None


# Q2: Detect a CYCLE (Loop) in Linked List - Floyd's Cycle Detection (Tortoise & Hare)
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next          # 1 step
        fast = fast.next.next     # 2 steps
        if slow == fast:
            return True           # dono mile matlab CYCLE hai
    return False

# Test: cycle wali list manually bana ke check kar sakte hain
n1, n2, n3 = Node(1), Node(2), Node(3)
n1.next, n2.next, n3.next = n2, n3, n1   # cycle bana diya
print(has_cycle(n1))   # Output: True


# Q3: Find MIDDLE element of Linked List (Slow-Fast Pointer)
def find_middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow.data

ll3 = SinglyLinkedList()
ll3.from_list([1, 2, 3, 4, 5])
print(find_middle(ll3.head))   # Output: 3


# Q4: Remove Nth Node from End (Two Pointer Technique)
def remove_nth_from_end(head, n):
    dummy = Node(0)
    dummy.next = head
    fast = slow = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next:
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next
    return dummy.next

ll4 = SinglyLinkedList()
ll4.from_list([1, 2, 3, 4, 5])
ll4.head = remove_nth_from_end(ll4.head, 2)
ll4.display()   # Output: 1 -> 2 -> 3 -> 5 -> None


# Q5: Merge Two Sorted Linked Lists
def merge_sorted_lists(l1, l2):
    dummy = Node(0)
    tail = dummy
    while l1 and l2:
        if l1.data <= l2.data:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 if l1 else l2
    return dummy.next

la = SinglyLinkedList()
la.from_list([1, 3, 5])
lb = SinglyLinkedList()
lb.from_list([2, 4, 6])

merged_head = merge_sorted_lists(la.head, lb.head)
result = SinglyLinkedList()
result.head = merged_head
result.display()   # Output: 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> None


# Q6: Check if Linked List is a PALINDROME
def is_palindrome(head):
    values = []
    current = head
    while current:
        values.append(current.data)
        current = current.next
    return values == values[::-1]

lp = SinglyLinkedList()
lp.from_list([1, 2, 3, 2, 1])
print(is_palindrome(lp.head))   # Output: True


# Q7: Find INTERSECTION point of Two Linked Lists
def get_intersection_node(headA, headB):
    a, b = headA, headB
    while a != b:
        a = a.next if a else headB
        b = b.next if b else headA
    return a   # None agar intersection nahi hai, warna wo common node


# Q8: Remove Duplicates from an UNSORTED Linked List
def remove_duplicates(head):
    if head is None:
        return head
    seen = {head.data}
    current = head
    while current.next:
        if current.next.data in seen:
            current.next = current.next.next
        else:
            seen.add(current.next.data)
            current = current.next
    return head

ld = SinglyLinkedList()
ld.from_list([1, 2, 3, 2, 1, 4])
ld.head = remove_duplicates(ld.head)
ld.display()   # Output: 1 -> 2 -> 3 -> 4 -> None


# ============================================================
# PART 10: IMPORTANT POINTS - Mistakes/Gotchas to Remember
# ============================================================

# POINT 1: Hamesha "head" ko None se initialize karo (empty list ke liye)

# POINT 2: Reverse karte waqt "next_node" ko SAVE karna mat bhoolo,
#          warna current.next change karne ke baad agla node KHO jayega

# POINT 3: Cycle detection ke liye Floyd's Algorithm (Slow-Fast pointer)
#          O(n) time, O(1) space me kaam karta hai - ye INTERVIEW FAVOURITE hai

# POINT 4: Doubly Linked List me DELETE karte waqt "prev" aur "next"
#          DONO update karna zaroori hai, warna links toot jaayenge

# POINT 5: Linked List me RANDOM ACCESS (jaise arr[5]) NAHI hota -
#          hamesha traverse karna padta hai HEAD se

# POINT 6: "Dummy Node" technique bahut common hai jab HEAD khud
#          change ho sakta hai (jaise delete/merge operations me) -
#          isse edge cases (empty list, head delete) handle karna aasan ho jata hai

# POINT 7: Circular Linked List print karte waqt COUNT/LIMIT lagana
#          zaroori hai, warna INFINITE LOOP ho jayega


# ============================================================
# Quick Revision
# ============================================================

# Linked List
#     -> Nodes jo memory me non-contiguous hote hain, next pointer se jude hote hain
#
# Singly Linked List
#     -> Har node sirf agle node ko point karta hai
#
# Doubly Linked List
#     -> Har node agle AUR pichle dono ko point karta hai
#
# Circular Linked List
#     -> Last node wapas head ko point karta hai
#
# Key Techniques
#     -> Slow-Fast Pointer (cycle detect, middle find),
#        Dummy Node (edge cases handle karna),
#        Reverse (prev/current/next tracking)


# ============================================================
# Easy Memory Trick
# ============================================================

# Singly LL    -> "ONE WAY STREET"
# Doubly LL    -> "TWO WAY STREET"
# Circular LL  -> "ROUND AND ROUND"
# Slow-Fast Pointer -> "TORTOISE AND HARE"
# Dummy Node   -> "FAKE HEAD FOR SAFETY"
