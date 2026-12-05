# DSA: Recursion & Backtracking (Deep Dive) - Concepts, Patterns, Interview Questions

# Recursion ek technique hai jisme FUNCTION khud ko KHUD CALL karta hai
# kisi problem ko CHHOTE-CHHOTE subproblems me todne ke liye.
# Backtracking, Recursion ka hi EXTENSION hai - jisme hum SAARE POSSIBLE
# solutions try karte hain, aur jo galat path ho use "UNDO" (backtrack)
# karke doosra path try karte hain.


# ============================================================
# PART 1: Recursion Kya Hai? (Basic Concept)
# ============================================================

# Har recursive function me 2 CHEEZEIN ZAROORI hoti hain:
# 1. BASE CASE  -> Jaha function RUK jaye (recursion khatam ho)
# 2. RECURSIVE CASE -> Jaha function KHUD ko CHHOTE input ke sath call kare

def factorial(n):
    if n == 0 or n == 1:      # BASE CASE
        return 1
    return n * factorial(n - 1)   # RECURSIVE CASE (chhota input: n-1)

print(factorial(5))   # Output: 120

# NOTE: Agar BASE CASE na ho, to function INFINITE calls karega,
# aur "RecursionError: maximum recursion depth exceeded" aayega


# ============================================================
# PART 2: Recursion INTERNALLY Kaise Kaam Karta Hai (Call Stack)
# ============================================================

# Har function call ek naya "STACK FRAME" banata hai (memory me),
# jisme us call ke LOCAL variables store hote hain. Jab function
# RETURN karta hai, to uska frame stack se POP ho jata hai.

def factorial_traced(n, depth=0):
    print("  " * depth + f"Calling factorial({n})")
    if n == 0 or n == 1:
        print("  " * depth + f"Returning 1")
        return 1
    result = n * factorial_traced(n - 1, depth + 1)
    print("  " * depth + f"Returning {result}")
    return result

factorial_traced(4)
# Output:
# Calling factorial(4)
#   Calling factorial(3)
#     Calling factorial(2)
#       Calling factorial(1)
#       Returning 1
#     Returning 2
#   Returning 6
# Returning 24

# VISUALIZATION (Call Stack):
#
#   factorial(1)  <- TOP (last called, first returns)
#   factorial(2)
#   factorial(3)
#   factorial(4)  <- BOTTOM (first called, last returns)
#
# Ye "LIFO" (Last In First Out) hai - bilkul STACK data structure jaisa!
# (Isiliye Stack module me humne padha tha ki recursion internally
# Call Stack use karta hai)


# ============================================================
# PART 3: Types of Recursion
# ============================================================

# 1. TAIL Recursion -> Recursive call function ka SABSE AKHRI statement hota hai
def factorial_tail(n, accumulator=1):
    if n == 0 or n == 1:
        return accumulator
    return factorial_tail(n - 1, n * accumulator)   # koi pending operation nahi baaki

# NOTE: Python TAIL CALL OPTIMIZATION nahi karta (C/Java ke ulat) -
# isliye Python me tail recursion se STACK OVERFLOW se nahi bachte,
# lekin ye ek IMPORTANT CONCEPT hai algorithmic thinking ke liye


# 2. NON-TAIL Recursion -> Recursive call ke BAAD kuch operation baaki hota hai
def factorial_non_tail(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_non_tail(n - 1)   # multiplication PENDING hai call ke baad


# 3. HEAD Recursion -> Recursive call SABSE PEHLE hota hai, kaam BAAD me
def print_head_recursion(n):
    if n == 0:
        return
    print_head_recursion(n - 1)   # PEHLE recursive call
    print(n)                       # phir kaam

print_head_recursion(5)
# Output: 1 2 3 4 5 (REVERSE order me print hota hai kyunki call PEHLE hota hai)


# 4. TREE Recursion -> Function apne AAP ko MULTIPLE BAAR call karta hai
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)   # 2 recursive calls -> TREE banta hai

print(fibonacci(6))   # Output: 8

#                    fib(6)
#                  /        \
#              fib(5)        fib(4)
#             /     \        /     \
#         fib(4)  fib(3)  fib(3)  fib(2)
#         ...
# NOTE: Ye BAHUT INEFFICIENT hai (O(2^n)) kyunki SAME subproblems
# BAAR BAAR calculate hote hain - isiliye MEMOIZATION zaroori hai


# 5. MUTUAL/INDIRECT Recursion -> Do functions EK DOOSRE ko call karte hain
def is_even(n):
    if n == 0:
        return True
    return is_odd(n - 1)

def is_odd(n):
    if n == 0:
        return False
    return is_even(n - 1)

print(is_even(10))   # Output: True
print(is_odd(7))     # Output: True


# ============================================================
# PART 4: Optimization - MEMOIZATION (Recursion ko FAST banana)
# ============================================================

# Fibonacci ko O(2^n) se O(n) tak lane ka tarika - already SOLVED
# subproblems ka result STORE kar lo (functools file me detail se padha tha)

from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci_memo(n):
    if n <= 1:
        return n
    return fibonacci_memo(n - 1) + fibonacci_memo(n - 2)

print(fibonacci_memo(50))   # Output: 12586269025 (INSTANT, bina memo ke ye practically nahi chalta)

# Manual memoization (bina lru_cache ke, dictionary se)
def fibonacci_manual_memo(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci_manual_memo(n - 1, memo) + fibonacci_manual_memo(n - 2, memo)
    return memo[n]

print(fibonacci_manual_memo(50))   # Output: 12586269025


# ============================================================
# PART 5: Recursion vs Iteration - Kab Kya Use Karein
# ============================================================

# RECURSION:
#   + Code CHHOTA aur READABLE hota hai (Tree/Graph problems me ye NATURAL fit hai)
#   + Divide & Conquer, Backtracking jaise algorithms me ZAROORI hai
#   - EXTRA memory lagti hai (Call Stack)
#   - Deep recursion me "Stack Overflow" ho sakta hai (Python default limit ~1000)
#
# ITERATION:
#   + Memory-efficient (O(1) extra space agar loop simple ho)
#   + FASTER hota hai (function call overhead nahi hota)
#   - Complex problems (Tree traversal, Backtracking) me code LEKHNA mushkil ho jata hai

import sys
print(sys.getrecursionlimit())   # Output: 1000 (default limit)
# sys.setrecursionlimit(5000)    # Zaroorat pade to badha sakte hain (risky hai)


# ============================================================
# PART 6: Classic Recursion Problems
# ============================================================

# 1. Sum of Digits
def sum_of_digits(n):
    if n == 0:
        return 0
    return n % 10 + sum_of_digits(n // 10)

print(sum_of_digits(12345))   # Output: 15


# 2. Power Function (FAST - Divide and Conquer approach)
def power(base, exp):
    if exp == 0:
        return 1
    if exp % 2 == 0:
        half = power(base, exp // 2)
        return half * half
    return base * power(base, exp - 1)

print(power(2, 10))   # Output: 1024
# Time: O(log n) instead of normal O(n) loop - kyunki har step me exp AADHA ho jata hai


# 3. Reverse a String using Recursion
def reverse_string(s):
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]

print(reverse_string("hello"))   # Output: olleh


# 4. Check Palindrome using Recursion
def is_palindrome_recursive(s, left=0, right=None):
    if right is None:
        right = len(s) - 1
    if left >= right:
        return True
    if s[left] != s[right]:
        return False
    return is_palindrome_recursive(s, left + 1, right - 1)

print(is_palindrome_recursive("madam"))   # Output: True


# 5. GCD (Euclidean Algorithm - Recursion se elegant)
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

print(gcd(48, 18))   # Output: 6


# 6. Tower of Hanoi (CLASSIC recursion problem)
def tower_of_hanoi(n, source, auxiliary, destination):
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    tower_of_hanoi(n - 1, source, destination, auxiliary)
    print(f"Move disk {n} from {source} to {destination}")
    tower_of_hanoi(n - 1, auxiliary, source, destination)

tower_of_hanoi(3, 'A', 'B', 'C')
# Output:
# Move disk 1 from A to C
# Move disk 2 from A to B
# Move disk 1 from C to B
# Move disk 3 from A to C
# Move disk 1 from B to A
# Move disk 2 from B to C
# Move disk 1 from A to C
# Total moves = 2^n - 1


# ============================================================
# PART 7: BACKTRACKING - Concept
# ============================================================

# Backtracking ek approach hai jisme hum EK-EK karke CHOICES try
# karte hain. Agar current choice se AAGE koi solution NAHI ban
# raha, to hum us choice ko UNDO (backtrack) karke DOOSRI choice
# try karte hain.
#
# GENERAL TEMPLATE (Isse YAAD rakho - sab backtracking problems isi pattern pe hain):
#
# def backtrack(current_state):
#     if is_solution(current_state):
#         save_result(current_state)
#         return
#     for choice in get_choices(current_state):
#         if is_valid(choice):
#             make_choice(choice)       # CHOOSE
#             backtrack(current_state)   # EXPLORE
#             undo_choice(choice)        # UN-CHOOSE (BACKTRACK - yahi asli step hai)


# ============================================================
# PART 8: Backtracking Problem 1 - Generate All Subsets (Power Set)
# ============================================================

def subsets(nums):
    result = []

    def backtrack(start, current):
        result.append(current[:])   # HAR state ek valid subset hai
        for i in range(start, len(nums)):
            current.append(nums[i])       # CHOOSE
            backtrack(i + 1, current)      # EXPLORE
            current.pop()                   # UN-CHOOSE (backtrack)

    backtrack(0, [])
    return result

print(subsets([1, 2, 3]))
# Output: [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]


# ============================================================
# PART 9: Backtracking Problem 2 - Permutations
# ============================================================

def permutations(nums):
    result = []

    def backtrack(current, remaining):
        if not remaining:
            result.append(current[:])
            return
        for i in range(len(remaining)):
            current.append(remaining[i])                          # CHOOSE
            backtrack(current, remaining[:i] + remaining[i+1:])     # EXPLORE (baaki elements)
            current.pop()                                           # UN-CHOOSE

    backtrack([], nums)
    return result

print(permutations([1, 2, 3]))
# Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]


# ============================================================
# PART 10: Backtracking Problem 3 - Combination Sum
# ============================================================

def combination_sum(candidates, target):
    result = []

    def backtrack(start, current, remaining_target):
        if remaining_target == 0:
            result.append(current[:])
            return
        if remaining_target < 0:
            return   # INVALID path - backtrack ho jayega automatically

        for i in range(start, len(candidates)):
            current.append(candidates[i])
            # "i" (not i+1) pass kiya kyunki SAME element DOBARA use ho sakta hai
            backtrack(i, current, remaining_target - candidates[i])
            current.pop()

    backtrack(0, [], target)
    return result

print(combination_sum([2, 3, 6, 7], 7))
# Output: [[2, 2, 3], [7]]


# ============================================================
# PART 11: Backtracking Problem 4 - N-Queens (CLASSIC INTERVIEW QUESTION)
# ============================================================

def solve_n_queens(n):
    result = []
    board = [["."] * n for _ in range(n)]

    def is_safe(row, col):
        # Check COLUMN (upar ki taraf)
        for i in range(row):
            if board[i][col] == "Q":
                return False
        # Check LEFT DIAGONAL
        i, j = row - 1, col - 1
        while i >= 0 and j >= 0:
            if board[i][j] == "Q":
                return False
            i -= 1
            j -= 1
        # Check RIGHT DIAGONAL
        i, j = row - 1, col + 1
        while i >= 0 and j < n:
            if board[i][j] == "Q":
                return False
            i -= 1
            j += 1
        return True

    def backtrack(row):
        if row == n:
            result.append(["".join(r) for r in board])
            return
        for col in range(n):
            if is_safe(row, col):
                board[row][col] = "Q"     # CHOOSE
                backtrack(row + 1)          # EXPLORE
                board[row][col] = "."      # UN-CHOOSE (backtrack)

    backtrack(0)
    return result

solutions = solve_n_queens(4)
print(len(solutions))   # Output: 2 (4-Queens ke 2 solutions hote hain)
for row in solutions[0]:
    print(row)
# Output:
# .Q..
# ...Q
# Q...
# ..Q.


# ============================================================
# PART 12: Backtracking Problem 5 - Sudoku Solver (Advanced)
# ============================================================

def solve_sudoku(board):
    def is_valid(row, col, num):
        for i in range(9):
            if board[row][i] == num or board[i][col] == num:
                return False
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                if board[i][j] == num:
                    return False
        return True

    def backtrack():
        for row in range(9):
            for col in range(9):
                if board[row][col] == ".":
                    for num in "123456789":
                        if is_valid(row, col, num):
                            board[row][col] = num       # CHOOSE
                            if backtrack():               # EXPLORE
                                return True
                            board[row][col] = "."         # UN-CHOOSE
                    return False   # KOI digit fit nahi hui - backtrack karo
        return True   # Poora board bhar gaya - SOLVED

    backtrack()
    return board

# NOTE: Real sudoku board diya jaye to ye function use hota hai
# (yaha bas structure/pattern dikhaya hai)


# ============================================================
# PART 13: Backtracking Problem 6 - Word Search (2D Grid)
# ============================================================

def word_search(board, word):
    rows, cols = len(board), len(board[0])

    def backtrack(row, col, index):
        if index == len(word):
            return True
        if (row < 0 or row >= rows or col < 0 or col >= cols or
            board[row][col] != word[index]):
            return False

        temp = board[row][col]
        board[row][col] = "#"   # MARK visited (temporarily)

        found = (backtrack(row+1, col, index+1) or
                 backtrack(row-1, col, index+1) or
                 backtrack(row, col+1, index+1) or
                 backtrack(row, col-1, index+1))

        board[row][col] = temp   # UN-MARK (backtrack)
        return found

    for r in range(rows):
        for c in range(cols):
            if backtrack(r, c, 0):
                return True
    return False

grid = [
    ['A','B','C','E'],
    ['S','F','C','S'],
    ['A','D','E','E']
]
print(word_search(grid, "ABCCED"))   # Output: True


# ============================================================
# PART 14: Backtracking Problem 7 - Rat in a Maze
# ============================================================

def rat_in_maze(maze):
    n = len(maze)
    solution = [[0] * n for _ in range(n)]

    def is_safe(row, col):
        return 0 <= row < n and 0 <= col < n and maze[row][col] == 1 and solution[row][col] == 0

    def backtrack(row, col):
        if row == n - 1 and col == n - 1:
            solution[row][col] = 1
            return True

        if is_safe(row, col):
            solution[row][col] = 1        # CHOOSE

            if backtrack(row + 1, col):     # Move DOWN
                return True
            if backtrack(row, col + 1):     # Move RIGHT
                return True

            solution[row][col] = 0          # UN-CHOOSE (backtrack)
            return False
        return False

    if backtrack(0, 0):
        return solution
    return "No path exists"

maze = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 1, 0, 0],
    [1, 1, 1, 1]
]
result = rat_in_maze(maze)
for row in result:
    print(row)
# Output:
# [1, 0, 0, 0]
# [1, 1, 0, 0]
# [0, 1, 0, 0]
# [0, 1, 1, 1]


# ============================================================
# PART 15: Time Complexity of Common Recursion/Backtracking Problems
# ============================================================

# Problem                    Time Complexity
# --------------------------------------------
# Factorial                    O(n)
# Fibonacci (no memo)           O(2^n)
# Fibonacci (with memo)          O(n)
# Power (fast, divide&conquer)    O(log n)
# Subsets                          O(2^n)
# Permutations                      O(n!)
# N-Queens                           O(n!) approx
# Combination Sum                     O(2^target) worst case


# ============================================================
# PART 16: IMPORTANT POINTS - Mistakes/Gotchas to Remember
# ============================================================

# POINT 1: BASE CASE hamesha SABSE PEHLE likho function ke andar,
#          warna infinite recursion + RecursionError aayega

# POINT 2: Recursion me MUTABLE default arguments (jaise def f(x, memo={}))
#          se SAAVDHAN raho - Python me default argument SIRF EK BAAR
#          banta hai (function definition ke time), isliye har call me
#          SAME dictionary object reuse hota hai (kabhi kabhi ye BUG create
#          kar deta hai agar function ko MULTIPLE independent calls ke
#          liye use karna ho)

# POINT 3: Backtracking me "UNDO" step (jaise current.pop(), board[i][j]="."/#)
#          MAT bhoolna - warna PURANA state agli iteration me carry ho
#          jayega aur GALAT results aayenge

# POINT 4: Fibonacci jaisi TREE RECURSION me MEMOIZATION lagana bahut
#          zaroori hai, warna EXPONENTIAL time lagega - chhote inputs
#          (n=40+) pe bhi practically HANG ho jayega

# POINT 5: Python me DEFAULT recursion limit 1000 hai - agar depth
#          isse zyada jaye (jaise linked list ki length 2000 ho aur
#          use recursively process karo), to RecursionError aayega

# POINT 6: Backtracking problems me "is_valid/is_safe" check LAGATE
#          RAHO PEHLE (pruning) - isse UNNECESSARY branches explore
#          karne se BACH jaate hain (N-Queens me diagonal check isi
#          liye hai)


# ============================================================
# Quick Revision
# ============================================================

# Recursion
#     -> Function khud ko call karta hai, BASE CASE + RECURSIVE CASE zaroori
#
# Call Stack
#     -> Har recursive call ek stack frame banata hai (LIFO order)
#
# Memoization
#     -> Repeated subproblems ka result STORE karna (Tree recursion ko FAST karna)
#
# Backtracking
#     -> CHOOSE -> EXPLORE -> UN-CHOOSE pattern, saare possibilities try karna
#
# Common Patterns
#     -> Subsets, Permutations, Combination Sum, N-Queens, Sudoku,
#        Word Search, Maze problems


# ============================================================
# Easy Memory Trick
# ============================================================

# Recursion       -> "FUNCTION CALLING ITSELF"
# Base Case       -> "WHERE IT STOPS"
# Call Stack      -> "LIFO - LAST CALLED, FIRST RETURNED"
# Memoization     -> "REMEMBER PAST RESULTS"
# Backtracking    -> "CHOOSE, EXPLORE, UN-CHOOSE"
# Tree Recursion  -> "MULTIPLE CALLS = EXPONENTIAL, USE MEMO"
