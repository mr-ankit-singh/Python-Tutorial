'''
# Python Multithreading & Multiprocessing (Deep Dive)

# Ye topic samajhne ke liye pehle 3 basic concepts clear hone chahiye:
  1. Process kya hota hai
  2. Thread kya hota hai
  3. GIL (Global Interpreter Lock) kya hai - Python ka SABSE IMPORTANT
     aur confusing concept in is topic me


# ============================================================
# PART 1: Process vs Thread - Basic Difference
# ============================================================

# PROCESS
# -------
  - Ek independent program jo apni khud ki memory space me chalta hai
  - Har process ke paas apna alag memory, resources hote hain
  - Ek process crash ho jaye to doosre process pe asar nahi padta
  - Heavy hote hain (create/switch karne me zyada time/memory lagta hai)
  Example: Chrome browser aur VS Code, ye 2 alag processes hain

# THREAD
# ------
  - Ek process ke ANDAR chalne wala chhota "unit of execution"
  - Ek hi process ke saare threads SAME memory share karte hain
  - Lightweight hote hain (create/switch karna fast hai)
  - Ek thread crash ho jaye to poora process crash ho sakta hai
  Example: Chrome browser me multiple tabs = multiple threads (roughly)


                    PROCESS
                       |
            +----------+----------+
            |                     |
        Thread 1              Thread 2
     (same memory share karte hain dono)


# ============================================================
# PART 2: GIL (Global Interpreter Lock) - SABSE IMPORTANT CONCEPT
# ============================================================

  GIL ek LOCK hai jo CPython (Python ka standard implementation) me hota hai.
  GIL ye ensure karta hai ki EK TIME PE SIRF EK THREAD hi Python bytecode
  execute kar sakta hai, chahe computer me kitne bhi CPU cores hon.
 
# ISKA MATLAB:
  - Multithreading Python me TRUE PARALLELISM nahi deta CPU-bound tasks ke liye
  - Lekin I/O-bound tasks (file read, network call, API call) ke liye
    multithreading BAHUT USEFUL hai, kyunki jab ek thread wait kar raha
    hota hai (jaise network response ka), GIL release ho jata hai aur
    doosra thread chal sakta hai.
 
# SIMPLE RULE:
  - CPU-bound task (heavy calculation)  -> Multiprocessing use karo
  - I/O-bound task (file/network/DB)     -> Multithreading use karo


                        GIL Impact
                            |
            +---------------+----------------+
            |                                |
      CPU-bound Task                   I/O-bound Task
      (calculations, loops)            (API calls, file read)
            |                                |
   Multithreading SLOW                Multithreading FAST
   (GIL blocks parallel exec)         (GIL release hota hai wait ke time)
            |                                |
   Use MULTIPROCESSING instead         Use MULTITHREADING
'''

# ============================================================
# PART 3: threading Module - Basics
# ============================================================

import threading
import time

def print_numbers():
    for i in range(5):
        print(f"Number: {i}")
        time.sleep(0.5)

def print_letters():
    for letter in "ABCDE":
        print(f"Letter: {letter}")
        time.sleep(0.5)

# Thread objects banana
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

# Threads start karna
t1.start()
t2.start()

# Main thread ko wait karwana jab tak dono threads khatam na ho jayein
t1.join()
t2.join()

print("Dono threads khatam ho gaye")

# Output (order thoda vary ho sakta hai, kyunki dono parallel chal rahe hain):
# Number: 0
# Letter: A
# Number: 1
# Letter: B
# ...
# Dono threads khatam ho gaye


# ============================================================
# PART 4: start() aur join() Samjho
# ============================================================

# start()  -> Thread ko actually RUN karna shuru karta hai (background me)
# join()   -> Main program ko WAIT karwata hai jab tak wo thread khatam na ho

# Agar join() na lagayein:

import threading
import time

def task():
    time.sleep(1)
    print("Task complete!")

t = threading.Thread(target=task)
t.start()
print("Main program aage badh gaya (thread ka wait nahi kiya)")

# Output (bina join ke):
# Main program aage badh gaya (thread ka wait nahi kiya)
# Task complete!   <- ye baad me print hoga (1 second baad)

# Agar join() lagate:
# t.start()
# t.join()   <- yaha tak main program RUK jayega jab tak task() khatam na ho
# print("Ab ye print hoga")


# ============================================================
# PART 5: Threading with Arguments
# ============================================================

import threading

def greet(name, times):
    for _ in range(times):
        print(f"Hello, {name}!")

t = threading.Thread(target=greet, args=("Ankit", 3))
t.start()
t.join()

# Output:
# Hello, Ankit!
# Hello, Ankit!
# Hello, Ankit!


# ============================================================
# PART 6: Multiple Threads with a Loop
# ============================================================

import threading
import time

def worker(worker_id):
    print(f"Worker {worker_id} shuru hua")
    time.sleep(1)
    print(f"Worker {worker_id} khatam hua")

threads = []
for i in range(5):
    t = threading.Thread(target=worker, args=(i,))
    threads.append(t)
    t.start()

# Sabhi threads ko wait karwana
for t in threads:
    t.join()

print("Sabhi workers khatam ho gaye")


# ============================================================
# PART 7: Race Condition - IMPORTANT PROBLEM
# ============================================================

# Race Condition tab hoti hai jab MULTIPLE THREADS ek SAME shared
# variable ko SAME TIME pe modify karne ki koshish karte hain,
# jisse result UNPREDICTABLE ho jata hai.

import threading

counter = 0

def increment():
    global counter
    for _ in range(100000):
        counter += 1    # Ye operation "atomic" nahi hai! (read + modify + write)

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()
t1.join()
t2.join()

print("Final counter value:", counter)
# Expected Output: 200000
# ACTUAL Output: Kabhi 200000 se KAM aa sakta hai (Race Condition ki wajah se)!
# Kyunki dono threads "counter" ko same time pe read/write karne ki
# koshish karte hain, aur beech me values overwrite ho jati hain.


# ============================================================
# PART 8: Solution - threading.Lock() (Mutex)
# ============================================================

# Lock ek "mutex" (mutual exclusion) hai jo ensure karta hai ki
# EK TIME PE SIRF EK THREAD hi critical section (shared data) 
# ko access kare.

import threading

counter = 0
lock = threading.Lock()

def increment():
    global counter
    for _ in range(100000):
        with lock:          # Lock acquire, kaam khatam hote hi auto-release
            counter += 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()
t1.join()
t2.join()

print("Final counter value:", counter)
# Output: 200000 (HAMESHA sahi aayega ab, Lock ki wajah se)


# Lock manually acquire/release karna (with statement ke bina)

lock = threading.Lock()

def safe_task():
    lock.acquire()
    try:
        print("Critical section me kaam ho raha hai")
    finally:
        lock.release()   # Zaroor release karo, warna deadlock ho jayega


# ============================================================
# PART 9: Deadlock - Jab Locks Galat Tarike se Use Hote Hain
# ============================================================

# Deadlock tab hota hai jab do ya zyada threads EK DOOSRE ke
# lock release hone ka WAIT karte reh jaate hain - infinite wait.

# Example (conceptually):
# Thread 1: lock_A acquire karta hai, phir lock_B chahiye
# Thread 2: lock_B acquire karta hai, phir lock_A chahiye
# Dono ek doosre ka wait karte reh jate hain -> DEADLOCK

# Solution:
# - Locks ko hamesha SAME ORDER me acquire karo sab threads me
# - Ya phir "with" statement use karo (auto-release guarantee karta hai)
# - Lock timeout use karo: lock.acquire(timeout=5)


# ============================================================
# PART 10: multiprocessing Module - Basics
# ============================================================

# multiprocessing GIL ko BYPASS karta hai kyunki har process ka
# APNA ALAG Python interpreter aur memory hota hai.
# Isliye ye TRUE PARALLELISM deta hai - multiple CPU cores use hote hain.
# Useful for: CPU-bound tasks (heavy calculations, image processing, etc.)

import multiprocessing
import time

def calculate_square(numbers):
    for n in numbers:
        time.sleep(0.1)
        print(f"Square of {n}: {n * n}")

if __name__ == "__main__":
    numbers = [1, 2, 3, 4]

    p1 = multiprocessing.Process(target=calculate_square, args=(numbers,))
    p1.start()
    p1.join()

    print("Process khatam ho gaya")

# NOTE: multiprocessing code ko hamesha
# "if __name__ == '__main__':" ke andar likhna chahiye,
# warna Windows pe infinite process creation ka error aa sakta hai.


# ============================================================
# PART 11: Multiple Processes Example
# ============================================================

import multiprocessing
import time

def worker(worker_id):
    print(f"Process {worker_id} shuru hua")
    time.sleep(1)
    print(f"Process {worker_id} khatam hua")

if __name__ == "__main__":
    processes = []
    for i in range(4):
        p = multiprocessing.Process(target=worker, args=(i,))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    print("Sabhi processes khatam ho gaye")


# ============================================================
# PART 12: Sharing Data Between Processes
# ============================================================

# NORMAL variables processes ke beech share NAHI hote
# (kyunki har process ki apni alag memory hoti hai).
# Data share karne ke liye special tools chahiye:
# - multiprocessing.Value  -> Single value share karne ke liye
# - multiprocessing.Array  -> Array share karne ke liye
# - multiprocessing.Queue  -> Queue jaisa data share karne ke liye

import multiprocessing

def increment_value(shared_value):
    for _ in range(1000):
        with shared_value.get_lock():   # thread/process-safe locking
            shared_value.value += 1

if __name__ == "__main__":
    shared_counter = multiprocessing.Value("i", 0)   # 'i' = integer type

    p1 = multiprocessing.Process(target=increment_value, args=(shared_counter,))
    p2 = multiprocessing.Process(target=increment_value, args=(shared_counter,))

    p1.start()
    p2.start()
    p1.join()
    p2.join()

    print("Final shared counter value:", shared_counter.value)
    # Output: 2000


# ============================================================
# PART 13: multiprocessing.Queue - Processes Ke Beech Communication
# ============================================================

import multiprocessing

def producer(q):
    for i in range(5):
        q.put(i)
        print(f"Produced: {i}")

def consumer(q):
    for _ in range(5):
        item = q.get()
        print(f"Consumed: {item}")

if __name__ == "__main__":
    q = multiprocessing.Queue()

    p1 = multiprocessing.Process(target=producer, args=(q,))
    p2 = multiprocessing.Process(target=consumer, args=(q,))

    p1.start()
    p1.join()      # Producer pehle poora chalne do
    p2.start()
    p2.join()


# ============================================================
# PART 14: Pool - Multiple Tasks ko Parallel me Chalane ka Easy Tarika
# ============================================================

# multiprocessing.Pool se hum ek function ko multiple inputs pe
# PARALLEL me run kar sakte hain, bina manually processes banaye.

import multiprocessing

def square(n):
    return n * n

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]

    with multiprocessing.Pool(processes=4) as pool:
        results = pool.map(square, numbers)

    print(results)
    # Output: [1, 4, 9, 16, 25]

# pool.map() -> Function ko list ke har element pe parallel apply karta hai
# Bahut useful hai bulk CPU-bound tasks ke liye (image processing,
# data crunching, etc.)


# ============================================================
# PART 15: ThreadPoolExecutor & ProcessPoolExecutor (concurrent.futures)
# ============================================================

# concurrent.futures module threading aur multiprocessing dono ko
# use karne ka MODERN aur CLEANER tarika deta hai.

from concurrent.futures import ThreadPoolExecutor
import time

def task(n):
    time.sleep(1)
    return f"Task {n} complete"

with ThreadPoolExecutor(max_workers=3) as executor:
    results = executor.map(task, [1, 2, 3])
    for result in results:
        print(result)

# Output:
# Task 1 complete
# Task 2 complete
# Task 3 complete
# (Sab lगभग 1 second me hi khatam ho jate hain, parallel chalne ki wajah se)


from concurrent.futures import ProcessPoolExecutor

def square(n):
    return n * n

if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(square, [1, 2, 3, 4, 5]))
    print(results)
    # Output: [1, 4, 9, 16, 25]

'''
# ============================================================
# PART 16: Threading vs Multiprocessing - FINAL Comparison
# ============================================================

# THREADING
# ---------
  - Same process ke andar chalte hain, memory SHARE hoti hai
  - Lightweight, fast create/switch
  - GIL ki wajah se CPU-bound tasks me TRUE parallelism nahi milta
  - I/O-bound tasks (file, network, DB, API calls) ke liye BEST hai
  - Race conditions ka risk hota hai -> Lock() use karna padta hai

# MULTIPROCESSING
# ----------------
  - Alag processes, alag memory (GIL bypass ho jata hai)
  - Heavy, create/switch karne me zyada resource lagta hai
  - CPU-bound tasks (heavy calculations) ke liye BEST hai (true parallelism)
  - Data share karna thoda complex hai (Value, Array, Queue use karne padte hain)
  - Race condition ka risk kam hota hai (memory alag hoti hai), 
    lekin shared resources (Value/Array) pe fir bhi Lock chahiye


# ============================================================
# Quick Decision Table
# ============================================================

# Task Type              -> Best Choice
# ------------------------------------------------
  File I/O                -> Threading
  Network/API calls       -> Threading (ya asyncio)
  Database queries        -> Threading
  Heavy math calculations -> Multiprocessing
  Image/Video processing  -> Multiprocessing
  Web scraping (many URLs)-> Threading
  Machine Learning training -> Multiprocessing


# ============================================================
# Quick Comparison
# ============================================================

  threading.Thread()         -> Naya thread banata hai
  thread.start() / join()    -> Thread start/wait karna
  threading.Lock()           -> Race condition rokne ke liye
  multiprocessing.Process()  -> Naya process banata hai
  multiprocessing.Value/Array -> Processes ke beech data share karna
  multiprocessing.Queue()    -> Processes ke beech communication
  Pool.map()                 -> Function ko parallel me multiple inputs pe chalana
  ThreadPoolExecutor          -> Modern, easy threading (concurrent.futures)
  ProcessPoolExecutor          -> Modern, easy multiprocessing (concurrent.futures)


# ============================================================
# Most Important Concepts Summary
# ============================================================

               Concurrency in Python
                         |
          +--------------+---------------+
          |                              |
      Threading                   Multiprocessing
          |                              |
    I/O-bound tasks              CPU-bound tasks
    (GIL releases on wait)       (Bypasses GIL - true parallel)
          |                              |
    Lock() for safety          Value/Array/Queue for sharing


# ============================================================
# Quick Revision
# ============================================================

  GIL             
    -> Sirf ek thread ek time pe Python bytecode chala sakta hai

  Threading       
    -> I/O-bound tasks ke liye best (lightweight, memory share)

  Multiprocessing 
    -> CPU-bound tasks ke liye best (true parallelism, alag memory)

  Race Condition  
    -> Jab multiple threads shared data ek sath modify karte hain

  Lock            
    -> Race condition rokne ke liye (ek time pe ek hi thread access kare)

  Deadlock        
    -> Jab threads ek doosre ke lock release hone ka infinite wait karein

  Pool / Executor 
    -> Multiple tasks ko easily parallel me chalane ka tarika



# ============================================================
# Easy Memory Trick
# ============================================================

  GIL              -> "ONE THREAD AT A TIME"
  Threading        -> "I/O WAIT = GOOD FOR THREADS"
  Multiprocessing  -> "CPU HEAVY = GOOD FOR PROCESSES"
  Lock             -> "ONE AT A TIME ACCESS"
  Deadlock         -> "STUCK WAITING FOREVER"
  Pool/Executor    -> "EASY PARALLEL RUNNING"

'''