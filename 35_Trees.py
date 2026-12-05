# DSA: Trees (Deep Dive) - Types, Implementation, Traversals, Algorithms, Interview Questions

# Tree ek NON-LINEAR, HIERARCHICAL data structure hai jisme
# elements ("Nodes") PARENT-CHILD relationship me organized hote hain.
# Array/Linked List/Stack/Queue sab LINEAR the (ek line me data),
# Tree pehla NON-LINEAR structure hai jo hum padh rahe hain.


# ============================================================
# PART 1: Tree Terminology (Basic Vocabulary - Zaroori hai)
# ============================================================

#              Root
#             /    \
#         Node A   Node B      <- Level 1
#          /  \        \
#      Node C  Node D  Node E  <- Level 2 (Leaf nodes: C, D, E)

# Root       -> Sabse upar wala node (koi parent nahi hota)
# Parent     -> Jis node ke neeche children hon
# Child      -> Parent ke neeche wale nodes
# Leaf       -> Jis node ke koi children na hon
# Sibling    -> Same parent wale nodes (jaise Node A aur Node B)
# Height     -> Root se sabse door leaf tak ka LONGEST path (edges count)
# Depth      -> Root se KISI SPECIFIC node tak ka path length
# Subtree    -> Kisi node aur uske descendants se bana chhota tree
# Degree     -> Ek node ke kitne children hain


# ============================================================
# PART 2: TYPES OF TREES (Complete Overview)
# ============================================================

'''
TREES
│
├── 1. General Tree           -> Har node ke KITNE BHI children ho sakte hain
│
├── 2. Binary Tree             -> Har node ke ZYADA SE ZYADA 2 children (left, right)
│   │
│   ├── Full Binary Tree       -> Har node ke 0 ya 2 children (kabhi 1 nahi)
│   ├── Complete Binary Tree   -> Saari levels bhari hon, last level LEFT se bhari ho
│   ├── Perfect Binary Tree    -> Saare leaf nodes SAME level pe, saare internal nodes 2 children wale
│   ├── Balanced Binary Tree   -> Height difference left-right subtree me <= 1
│   └── Degenerate/Skewed Tree -> Har node ka sirf 1 child (Linked List jaisa dikhta hai)
│
├── 3. Binary Search Tree (BST) -> Binary Tree + ORDERING property (left < root < right)
│   │
│   ├── AVL Tree                -> Self-Balancing BST (height difference max 1)
│   ├── Red-Black Tree          -> Self-Balancing BST (color-based balancing rules)
│   └── Splay Tree              -> Self-Adjusting BST (recently accessed node root ban jata hai)
│
├── 4. Heap                     -> Complete Binary Tree + Heap Property (Min/Max)
│   (Isko hum ALAG SE detail me padhenge - agli file me)
│
├── 5. Trie (Prefix Tree)       -> Strings/words store karne ke liye special tree
│
├── 6. N-ary Tree               -> Har node ke ZYADA SE ZYADA N children
│
├── 7. B-Tree / B+ Tree         -> Databases/File systems me use hota hai (disk-optimized)
│
└── 8. Segment Tree / Fenwick Tree -> Range queries (sum/min/max) fast karne ke liye
'''


# ============================================================
# PART 3: Binary Tree - Node Class & Initialization
# ============================================================

class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# ---- TARIKA 1: Manually nodes jodkar tree banana ----
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

#          1
#        /   \
#       2     3
#      / \
#     4   5


# ---- TARIKA 2: List/Array se Tree banana (Level-order insertion) ----
def build_tree_from_list(values):
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = [root]
    i = 1

    while queue and i < len(values):
        current = queue.pop(0)
        if i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        i += 1
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        i += 1

    return root

tree = build_tree_from_list([1, 2, 3, 4, 5, None, 6])
#          1
#        /   \
#       2     3
#      / \     \
#     4   5     6


# ---- TARIKA 3: Recursive function se automatically insert karte jaana (BST ke liye) ----
class BSTNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def insert_bst(root, data):
    if root is None:
        return BSTNode(data)
    if data < root.data:
        root.left = insert_bst(root.left, data)
    else:
        root.right = insert_bst(root.right, data)
    return root

bst_root = None
for value in [50, 30, 70, 20, 40, 60, 80]:
    bst_root = insert_bst(bst_root, value)

#              50
#            /    \
#          30      70
#         /  \    /  \
#       20   40  60   80


# ============================================================
# PART 4: TREE TRAVERSALS (BAHUT IMPORTANT - Interview me hamesha aata hai)
# ============================================================

# 4 main traversal types hain:
# 1. Preorder   (Root -> Left -> Right)
# 2. Inorder    (Left -> Root -> Right)   -> BST me ye SORTED order deta hai!
# 3. Postorder  (Left -> Right -> Root)
# 4. Level Order (BFS - level by level, Queue use karke)


# ---- 1. PREORDER (Root -> Left -> Right) ----
def preorder(root):
    if root is None:
        return []
    return [root.data] + preorder(root.left) + preorder(root.right)

print(preorder(root))   # Output: [1, 2, 4, 5, 3]
# USE CASE: Tree ko COPY karna, prefix expression banana


# ---- 2. INORDER (Left -> Root -> Right) ----
def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.data] + inorder(root.right)

def inorder_bst(root):
    if root is None:
        return []
    return inorder_bst(root.left) + [root.data] + inorder_bst(root.right)

print(inorder(root))            # Output: [4, 2, 5, 1, 3]
print(inorder_bst(bst_root))    # Output: [20, 30, 40, 50, 60, 70, 80]  <- SORTED!
# IMPORTANT: BST ka Inorder traversal HAMESHA SORTED order deta hai


# ---- 3. POSTORDER (Left -> Right -> Root) ----
def postorder(root):
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.data]

print(postorder(root))   # Output: [4, 5, 2, 3, 1]
# USE CASE: Tree ko DELETE karna (pehle children delete karo, phir khud),
# postfix expression banana


# ---- 4. LEVEL ORDER (BFS - Queue use hota hai) ----
from collections import deque

def level_order(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.data)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result

print(level_order(root))   # Output: [1, 2, 3, 4, 5]


# Level Order with LEVEL SEPARATION (bahut common interview question)
def level_order_by_levels(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        current_level = []
        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node.data)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(current_level)
    return result

print(level_order_by_levels(root))   # Output: [[1], [2, 3], [4, 5]]


# ---- ITERATIVE Traversals (bina recursion ke - Stack use karke) ----
# Interview me kabhi kabhi "bina recursion ke likho" pucha jata hai

def preorder_iterative(root):
    if root is None:
        return []
    result = []
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node.data)
        if node.right:
            stack.append(node.right)   # right pehle push karo (left pehle process ho)
        if node.left:
            stack.append(node.left)
    return result

print(preorder_iterative(root))   # Output: [1, 2, 4, 5, 3]


# ============================================================
# PART 5: Binary Search Tree (BST) - Full Operations
# ============================================================

# BST Property: LEFT subtree ke SAARE values < ROOT < RIGHT subtree ke SAARE values
# Isi property ki wajah se SEARCH, INSERT, DELETE sab O(log n) me ho jaate hain
# (agar tree BALANCED ho - worst case O(n) agar SKEWED ho jaye)

# Search in BST
def search_bst(root, target):
    if root is None or root.data == target:
        return root
    if target < root.data:
        return search_bst(root.left, target)
    return search_bst(root.right, target)

result = search_bst(bst_root, 40)
print(result.data if result else "Not Found")   # Output: 40


# Delete in BST (3 CASES - IMPORTANT)
def delete_bst(root, key):
    if root is None:
        return root

    if key < root.data:
        root.left = delete_bst(root.left, key)
    elif key > root.data:
        root.right = delete_bst(root.right, key)
    else:
        # CASE 1: Node ka koi child nahi (leaf node)
        if root.left is None and root.right is None:
            return None
        # CASE 2: Node ka sirf EK child hai
        elif root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        # CASE 3: Node ke DONO children hain
        # -> RIGHT subtree ka MINIMUM value dhundo (inorder successor)
        # -> usse current node ki value se replace karo
        # -> phir us successor ko right subtree se delete karo
        else:
            successor = root.right
            while successor.left:
                successor = successor.left
            root.data = successor.data
            root.right = delete_bst(root.right, successor.data)

    return root

bst_root = delete_bst(bst_root, 30)
print(inorder_bst(bst_root))   # Output: [20, 40, 50, 60, 70, 80]


# Find Min/Max in BST
def find_min(root):
    while root.left:
        root = root.left
    return root.data

def find_max(root):
    while root.right:
        root = root.right
    return root.data

print(find_min(bst_root))   # Output: 20
print(find_max(bst_root))   # Output: 80


# ============================================================
# PART 6: Important Tree Algorithms & Concepts
# ============================================================

# 1. Height of a Tree
def height(root):
    if root is None:
        return -1   # edges count karne ke liye -1 (agar nodes count karne ho to 0)
    return 1 + max(height(root.left), height(root.right))

print(height(root))   # Output: 2


# 2. Count Total Nodes
def count_nodes(root):
    if root is None:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)

print(count_nodes(root))   # Output: 5


# 3. Diameter of a Tree (Longest path between ANY two nodes)
def diameter(root):
    diameter_result = [0]

    def height_helper(node):
        if node is None:
            return 0
        left_height = height_helper(node.left)
        right_height = height_helper(node.right)
        diameter_result[0] = max(diameter_result[0], left_height + right_height)
        return 1 + max(left_height, right_height)

    height_helper(root)
    return diameter_result[0]

print(diameter(root))   # Output: 3 (edges: 4->2->1->3 ya 5->2->1->3)


# 4. Check if Tree is BALANCED
def is_balanced(root):
    def check(node):
        if node is None:
            return 0, True
        left_height, left_balanced = check(node.left)
        right_height, right_balanced = check(node.right)
        balanced = left_balanced and right_balanced and abs(left_height - right_height) <= 1
        return 1 + max(left_height, right_height), balanced

    _, balanced = check(root)
    return balanced

print(is_balanced(root))   # Output: True


# 5. Check if Tree is a VALID BST
def is_valid_bst(root, min_val=float('-inf'), max_val=float('inf')):
    if root is None:
        return True
    if not (min_val < root.data < max_val):
        return False
    return (is_valid_bst(root.left, min_val, root.data) and
            is_valid_bst(root.right, root.data, max_val))

print(is_valid_bst(bst_root))   # Output: True


# 6. Lowest Common Ancestor (LCA) - BAHUT COMMON QUESTION

# LCA in a BST (fast, uses BST property)
def lca_bst(root, n1, n2):
    if root is None:
        return None
    if n1 < root.data and n2 < root.data:
        return lca_bst(root.left, n1, n2)
    if n1 > root.data and n2 > root.data:
        return lca_bst(root.right, n1, n2)
    return root

lca_node = lca_bst(bst_root, 20, 40)
print(lca_node.data if lca_node else None)   # Output: (unka common ancestor)


# LCA in a normal Binary Tree (BST property nahi use kar sakte)
def lca_binary_tree(root, n1, n2):
    if root is None or root.data == n1 or root.data == n2:
        return root
    left = lca_binary_tree(root.left, n1, n2)
    right = lca_binary_tree(root.right, n1, n2)
    if left and right:
        return root
    return left if left else right

lca_node2 = lca_binary_tree(root, 4, 5)
print(lca_node2.data)   # Output: 2


# 7. Mirror/Invert a Binary Tree
def invert_tree(root):
    if root is None:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


# 8. Symmetric Tree Check (Tree apna khud ka mirror hai kya)
def is_symmetric(root):
    def is_mirror(t1, t2):
        if t1 is None and t2 is None:
            return True
        if t1 is None or t2 is None:
            return False
        return (t1.data == t2.data and
                is_mirror(t1.left, t2.right) and
                is_mirror(t1.right, t2.left))

    return is_mirror(root, root) if root else True


# 9. Path Sum (Root to Leaf, given target sum exist karta hai kya)
def has_path_sum(root, target):
    if root is None:
        return False
    if root.left is None and root.right is None:
        return root.data == target
    remaining = target - root.data
    return has_path_sum(root.left, remaining) or has_path_sum(root.right, remaining)

print(has_path_sum(root, 7))   # Output: True (1 -> 2 -> 4 = 7)


# 10. Serialize and Deserialize a Binary Tree (Interview FAVOURITE - Amazon/Google)
def serialize(root):
    result = []
    def helper(node):
        if node is None:
            result.append("None")
            return
        result.append(str(node.data))
        helper(node.left)
        helper(node.right)
    helper(root)
    return ",".join(result)

def deserialize(data):
    values = iter(data.split(","))
    def helper():
        val = next(values)
        if val == "None":
            return None
        node = TreeNode(int(val))
        node.left = helper()
        node.right = helper()
        return node
    return helper()

serialized = serialize(root)
print(serialized)   # Output: "1,2,4,None,None,5,None,None,3,None,None"
deserialized_tree = deserialize(serialized)
print(preorder(deserialized_tree))   # Output: [1, 2, 4, 5, 3] (same tree wapas mil gaya)


# ============================================================
# PART 7: Self-Balancing Trees (AVL, Red-Black) - CONCEPT
# ============================================================

# PROBLEM with normal BST: Agar hum SORTED data insert karte jaayein
# (jaise 1, 2, 3, 4, 5), to BST SKEWED (Linked List jaisa) ban jata hai
# aur saari operations O(n) ho jaati hain instead of O(log n)!

skewed_root = None
for value in [1, 2, 3, 4, 5]:   # sorted order me insert kiya
    skewed_root = insert_bst(skewed_root, value)
print(height(skewed_root))   # Output: 4 (BAHUT SKEWED - Linked List jaisa)

# SOLUTION: AVL Tree ya Red-Black Tree - ye SELF-BALANCING hote hain

# AVL Tree:
# - Har node ka "Balance Factor" = height(left) - height(right), jo -1, 0, ya 1 hona CHAHIYE
# - Agar insert/delete ke baad ye violate ho, to ROTATIONS (LL, RR, LR, RL) se fix karte hain
# - GUARANTEE: Height HAMESHA O(log n) rehti hai

# Red-Black Tree:
# - Har node RED ya BLACK color ka hota hai, kuch RULES follow karte hain:
#   1. Root hamesha BLACK
#   2. Red node ke children BLACK hone chahiye (2 RED consecutive nahi ho sakte)
#   3. Root se har leaf tak BLACK nodes ki count SAME honi chahiye
# - AVL se THODA KAM strictly balanced, isliye INSERT/DELETE FASTER hote hain
#   (kam rotations lagte hain), lekin SEARCH thoda slower ho sakta hai AVL se

# PRACTICAL USE: Python ke andar dict/set (Hash Table) use hote hain, lekin
# Java ka TreeMap/TreeSet Red-Black Tree use karta hai. Linux kernel scheduler
# bhi Red-Black Tree use karta hai!


# ============================================================
# PART 8: Trie (Prefix Tree) - Strings ke liye Special Tree
# ============================================================

# Trie ka use hota hai jab humein STRINGS ke PREFIX efficiently
# search/store karne hon (jaise autocomplete, spell checker)

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word

    def starts_with(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

trie = Trie()
trie.insert("apple")
trie.insert("app")

print(trie.search("app"))          # Output: True
print(trie.search("appl"))         # Output: False (poora word nahi hai)
print(trie.starts_with("appl"))    # Output: True (prefix ki tarah exist karta hai)

# USE CASE: Autocomplete, Spell Checker, IP Routing (longest prefix match),
# Word games (Boggle, Scrabble validation)


# ============================================================
# PART 9: Segment Tree - CONCEPT (Range Queries)
# ============================================================

# Segment Tree ka use hota hai jab humein BAAR BAAR RANGE QUERIES
# (jaise "index 2 se 5 tak ka sum kya hai") FAST karni ho,
# saath me UPDATES bhi honi ho (array modify ho sakta hai beech me)
#
# Normal approach: Har query pe O(n) loop laga do -> SLOW agar
# lakhon queries ho
# Segment Tree: Preprocessing O(n), har QUERY aur UPDATE O(log n)

class SegmentTree:
    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (2 * self.n)
        self.build(arr)

    def build(self, arr):
        for i in range(self.n):
            self.tree[self.n + i] = arr[i]
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]

    def update(self, index, value):
        index += self.n
        self.tree[index] = value
        while index > 1:
            index //= 2
            self.tree[index] = self.tree[2 * index] + self.tree[2 * index + 1]

    def query(self, left, right):
        # [left, right) range ka sum -> right EXCLUSIVE hai
        result = 0
        left += self.n
        right += self.n
        while left < right:
            if left % 2 == 1:
                result += self.tree[left]
                left += 1
            if right % 2 == 1:
                right -= 1
                result += self.tree[right]
            left //= 2
            right //= 2
        return result

seg_tree = SegmentTree([1, 3, 5, 7, 9, 11])
print(seg_tree.query(1, 4))   # Output: 15 (3+5+7)
seg_tree.update(1, 10)         # index 1 ki value ab 10 hai (3 se)
print(seg_tree.query(1, 4))   # Output: 22 (10+5+7)

# USE CASE: Range Sum/Min/Max Queries with Updates, Competitive Programming


# ============================================================
# PART 10: Time Complexity Table
# ============================================================

# Operation           Binary Tree    BST (Balanced)   BST (Skewed/Worst)
# ----------------------------------------------------------------------
# Search                 O(n)           O(log n)            O(n)
# Insert                  O(n)           O(log n)            O(n)
# Delete                  O(n)           O(log n)            O(n)
# Traversal (all types)   O(n)           O(n)                O(n)
# Height                  O(n)           O(log n)            O(n)

# AVL/Red-Black Tree: HAMESHA O(log n) GUARANTEED (chahe kaisa bhi data ho)
# Trie: Insert/Search = O(L), jaha L = word ki length
# Segment Tree: Build O(n), Query/Update O(log n)


# ============================================================
# PART 11: Use Cases (Kab Kaunsa Tree Use Karein)
# ============================================================

# General Tree/N-ary Tree  -> File systems (folders/subfolders), Org charts
# Binary Tree                -> Expression parsing, Decision trees
# BST                        -> Sorted data with fast search/insert/delete
# AVL/Red-Black Tree          -> Jab GUARANTEED O(log n) chahiye (databases, TreeMap)
# Heap                       -> Priority Queue, Kth largest/smallest (agli file me)
# Trie                       -> Autocomplete, Spell Checker, Dictionary
# B-Tree/B+ Tree              -> Databases, File Systems (disk-based storage)
# Segment Tree/Fenwick Tree    -> Range queries with updates (Competitive Programming)


# ============================================================
# PART 12: IMPORTANT POINTS - Mistakes/Gotchas to Remember
# ============================================================

# POINT 1: BST ka INORDER traversal HAMESHA sorted order deta hai -
#          isse "is this a valid BST" check karne ka SHORTCUT bhi milta hai

# POINT 2: BST me agar data SORTED order me insert karo, to wo
#          SKEWED (Linked List jaisa) ban jata hai - worst case O(n)!
#          Isiliye AVL/Red-Black Tree jaisi SELF-BALANCING trees zaroori hain

# POINT 3: "Height" definition me confusion hoti hai - kabhi EDGES count
#          karte hain (leaf = height 0), kabhi NODES count karte hain
#          (leaf = height 1). Interview me CLARIFY kar lena kaunsa convention chahiye

# POINT 4: LCA algorithm BST aur Normal Binary Tree me DIFFERENT hota hai -
#          BST me property (left<root<right) use hoti hai (FAST),
#          Normal tree me poora traverse karna padta hai

# POINT 5: Tree delete karte waqt Node ke 2 children ho to INORDER
#          SUCCESSOR (right subtree ka minimum) ya INORDER PREDECESSOR
#          (left subtree ka maximum) use hota hai - dono valid hain

# POINT 6: Recursion Tree problems me BASE CASE (root is None) hamesha
#          SABSE PEHLE likho, warna NoneType errors aayenge


# ============================================================
# Quick Revision
# ============================================================

# Tree
#     -> Non-linear, hierarchical data structure (parent-child relationship)
#
# Binary Tree
#     -> Har node ke max 2 children (left, right)
#
# BST
#     -> Binary Tree + ordering property (left < root < right)
#
# Traversals
#     -> Preorder (Root-Left-Right), Inorder (Left-Root-Right - SORTED for BST),
#        Postorder (Left-Right-Root), Level Order (BFS with Queue)
#
# Self-Balancing Trees
#     -> AVL, Red-Black - GUARANTEED O(log n) operations
#
# Trie
#     -> String prefix tree, autocomplete ke liye
#
# Segment Tree
#     -> Range queries with updates, O(log n)


# ============================================================
# Easy Memory Trick
# ============================================================

# Preorder    -> "ROOT FIRST (Root-Left-Right)"
# Inorder     -> "SORTED ORDER for BST (Left-Root-Right)"
# Postorder   -> "ROOT LAST (Left-Right-Root)"
# Level Order -> "BFS - QUEUE BASED"
# BST         -> "LEFT SMALL, RIGHT BIG"
# AVL/Red-Black -> "SELF BALANCING - GUARANTEED O(log n)"
# Trie        -> "PREFIX TREE FOR STRINGS"
