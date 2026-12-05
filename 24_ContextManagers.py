# Python Context Managers (Deep Dive)

# Context Manager ek aisa object hai jo "with" statement ke sath
# use hota hai, taaki RESOURCES (files, connections, locks) ko
# automatically SETUP aur CLEANUP kiya ja sake.
#
# Sabse common example: file handling
# Context manager ye guarantee deta hai ki resource properly
# CLOSE/RELEASE ho, chahe error aaye ya na aaye.


# ============================================================
# PART 1: Problem WITHOUT Context Manager
# ============================================================

# Normal tarika: file khud kholna aur khud close karna

file = open("example.txt", "w")
file.write("Hello World")
file.close()   # Ye MANUALLY likhna padta hai

# Problem: Agar write() ke beech me koi ERROR aa jaye,
# to close() kabhi call hi nahi hoga - file OPEN reh jayegi (resource leak)

file = open("example.txt", "w")
try:
    file.write("Hello World")
    # maan lo yaha koi error aa gaya
finally:
    file.close()   # Isliye try-finally use karna padta tha manually

# Ye pattern (try-finally) baar baar likhna painful hai -
# ISI PROBLEM ko SOLVE karta hai -> "with" statement


# ============================================================
# PART 2: Solution - "with" Statement (Context Manager)
# ============================================================

# "with" statement automatically resource close/cleanup kar deta hai,
# chahe error aaye ya na aaye - bina try-finally likhe.

with open("example.txt", "w") as file:
    file.write("Hello World")
# Yaha file AUTOMATICALLY close ho jati hai, jaise hi "with" block khatam hota hai

print(file.closed)   # Output: True (file already close ho chuki hai)


# with statement ke andar error aaye tab bhi cleanup hota hai

try:
    with open("example.txt", "w") as file:
        file.write("Hello")
        raise ValueError("Kuch galat ho gaya")
except ValueError as e:
    print("Error handle hua:", e)

print(file.closed)   # Output: True (file phir bhi close ho gayi)


# ============================================================
# PART 3: "with" Statement Internally Kaam Kaise Karta Hai
# ============================================================

# "with" statement kisi bhi object ke sath kaam karta hai jisme
# do special (dunder) methods defined hon:
#
# 1. __enter__(self)   -> "with" block SHURU hote hi call hota hai
#                          Ye jo bhi RETURN karta hai, wahi "as" wale
#                          variable me store hota hai
#
# 2. __exit__(self, exc_type, exc_value, traceback)
#                       -> "with" block KHATAM hote hi call hota hai
#                          (chahe normally khatam ho ya error se)
#                          Cleanup code yahan likha jata hai


# ============================================================
# PART 4: Custom Context Manager - Class Based (__enter__ / __exit__)
# ============================================================

class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        print("Resource khola ja raha hai (file open)...")
        self.file = open(self.filename, self.mode)
        return self.file    # Ye "as file" wale variable me jayega

    def __exit__(self, exc_type, exc_value, traceback):
        print("Resource band kiya ja raha hai (file close)...")
        if self.file:
            self.file.close()
        # False return karne ka matlab: exception ko suppress mat karo
        return False

with FileManager("example.txt", "w") as f:
    f.write("Custom Context Manager se likha gaya")

# Output:
# Resource khola ja raha hai (file open)...
# Resource band kiya ja raha hai (file close)...


# ============================================================
# PART 5: __exit__ ke Parameters Samjho (exc_type, exc_value, traceback)
# ============================================================

# Agar "with" block ke ANDAR koi exception (error) aata hai,
# to __exit__() ko exception ki details milti hain:
# - exc_type   -> Exception ka type (jaise ValueError)
# - exc_value  -> Exception ka message/value
# - traceback  -> Kaha error aaya, uski detail
#
# Agar koi error NAHI aaya, to teeno None hote hain.

class SafeDivision:
    def __enter__(self):
        print("Division shuru...")
        return self

    def divide(self, a, b):
        return a / b

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is ZeroDivisionError:
            print("Error handle hua: Zero se divide nahi kar sakte!")
            return True     # True return karne ka matlab: error SUPPRESS kar do
        print("Division khatam")
        return False

with SafeDivision() as sd:
    print(sd.divide(10, 2))    # Output: 5.0
    print(sd.divide(10, 0))    # Ye error dega, lekin __exit__ handle karega

# Output:
# Division shuru...
# 5.0
# Error handle hua: Zero se divide nahi kar sakte!

# NOTE: Agar __exit__ True return kare -> exception "suppress" ho jata hai
#       (program crash nahi hota, error yahi reh jata hai)
#       Agar __exit__ False/None return kare -> exception AAGE propagate hota hai


# ============================================================
# PART 6: contextlib Module - Easy Way to Make Context Managers
# ============================================================

# Class banake __enter__/__exit__ likhna kaafi code hai.
# contextlib module se hum GENERATOR function use karke
# context manager bana sakte hain - bahut chhota aur simple.

from contextlib import contextmanager

@contextmanager
def file_manager(filename, mode):
    print("Resource khola ja raha hai...")
    file = open(filename, mode)
    try:
        yield file          # Ye "as" wale variable me jayega
    finally:
        print("Resource band kiya ja raha hai...")
        file.close()

with file_manager("example.txt", "w") as f:
    f.write("contextlib se likha gaya")

# Output:
# Resource khola ja raha hai...
# Resource band kiya ja raha hai...

# Kaise samjhein:
# - yield se PEHLE ka code = __enter__ jaisa hai (setup)
# - yield ke BAAD ka code (try ke finally me) = __exit__ jaisa hai (cleanup)
# - yield jo value deta hai, wahi "as" variable me milta hai


# ============================================================
# PART 7: contextmanager + Exception Handling
# ============================================================

from contextlib import contextmanager

@contextmanager
def safe_division():
    print("Shuru...")
    try:
        yield
    except ZeroDivisionError:
        print("Error handle hua: Zero se divide nahi kar sakte!")
    finally:
        print("Khatam")

with safe_division():
    print(10 / 0)

# Output:
# Shuru...
# Error handle hua: Zero se divide nahi kar sakte!
# Khatam


# ============================================================
# PART 8: Multiple Context Managers Ek Sath
# ============================================================

# Ek "with" statement me multiple context managers use kar sakte hain,
# comma se separate karke.

with open("file1.txt", "w") as f1, open("file2.txt", "w") as f2:
    f1.write("File 1 ka data")
    f2.write("File 2 ka data")

# Dono files automatically close ho jayengi with block khatam hote hi


# ============================================================
# PART 9: contextlib.suppress() - Chhoti si Useful Utility
# ============================================================

# Kisi specific exception ko chup-chaap ignore karne ke liye
# (try-except ki jagah ek line me kaam ho jata hai)

from contextlib import suppress

with suppress(FileNotFoundError):
    with open("nonexistent_file.txt") as f:
        content = f.read()

print("Program crash nahi hua, aage chal raha hai")
# Output: Program crash nahi hua, aage chal raha hai


# ============================================================
# PART 10: Real-World Example 1 - Database Connection Manager
# ============================================================

class DatabaseConnection:
    def __enter__(self):
        print("Database se connect ho raha hai...")
        # yaha real connection banate (e.g. sqlite3.connect(...))
        self.connection = "FAKE_DB_CONNECTION"
        return self.connection

    def __exit__(self, exc_type, exc_value, traceback):
        print("Database connection band kiya ja raha hai...")
        # yaha real connection.close() call hota
        if exc_type:
            print(f"Error aaya: {exc_value}")
        return False

with DatabaseConnection() as conn:
    print("Query chal rahi hai using:", conn)

# Output:
# Database se connect ho raha hai...
# Query chal rahi hai using: FAKE_DB_CONNECTION
# Database connection band kiya ja raha hai...


# ============================================================
# PART 11: Real-World Example 2 - Timer Context Manager
# ============================================================

from contextlib import contextmanager
import time

@contextmanager
def timer():
    start = time.time()
    yield
    end = time.time()
    print(f"Time liya: {end - start:.4f} seconds")

with timer():
    total = sum(range(1000000))
    print("Sum calculate ho gaya:", total)

# Output:
# Sum calculate ho gaya: 499999500000
# Time liya: 0.0XXX seconds


# ============================================================
# PART 12: Real-World Example 3 - Threading Lock Context Manager
# ============================================================

import threading

lock = threading.Lock()

def safe_print(message):
    with lock:        # Lock automatically acquire aur release hota hai
        print(message)

safe_print("Ye thread-safe tarike se print ho raha hai")
# Output: Ye thread-safe tarike se print ho raha hai

# Bina "with" ke isko manually likhna padta:
# lock.acquire()
# try:
#     print(message)
# finally:
#     lock.release()


# ============================================================
# PART 13: Class-Based vs contextmanager-Based - Kab Kya Use Karein
# ============================================================

# Class-based (__enter__/__exit__):
#   -> Jab context manager complex hai (multiple methods/state chahiye)
#   -> Jab reusable class object banana hai
#
# @contextmanager (generator-based):
#   -> Jab context manager simple hai (sirf setup + cleanup)
#   -> Jab jaldi/chhota code likhna hai
#   -> Zyada readable hota hai chhote use-cases ke liye


# ============================================================
# Quick Comparison
# ============================================================

# with statement          -> Resource ko automatically manage karta hai
# __enter__()              -> Setup code (with block shuru hone pe)
# __exit__()                -> Cleanup code (with block khatam hone pe)
# @contextmanager          -> Generator se context manager banane ka easy tarika
# contextlib.suppress()    -> Specific exceptions ko ignore karna
# Multiple context managers -> Comma se ek sath use karna


# ============================================================
# Most Important Context Manager Use-Cases
# ============================================================

#                Context Managers
#                       |
#        +--------------+---------------+
#        |              |               |
#   File Handling   DB Connections   Locks/Threading
#        |              |               |
#   open()/close()   connect()/close() acquire()/release()


# ============================================================
# Quick Revision
# ============================================================

# with statement
#     -> Automatic resource setup + cleanup
#
# __enter__() / __exit__()
#     -> Class-based context manager ke special methods
#
# @contextmanager
#     -> contextlib ka decorator, generator se context manager banata hai
#
# yield (context manager me)
#     -> yield se pehle = setup, yield ke baad = cleanup
#
# suppress()
#     -> Specific exception ko chup-chaap ignore karna


# ============================================================
# Easy Memory Trick
# ============================================================

# with               -> "AUTO SETUP + CLEANUP"
# __enter__          -> "RESOURCE OPEN"
# __exit__           -> "RESOURCE CLOSE"
# @contextmanager    -> "YIELD = SETUP THEN CLEANUP"
# suppress()         -> "IGNORE THIS ERROR"
