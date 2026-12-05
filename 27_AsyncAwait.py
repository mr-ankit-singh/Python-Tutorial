# Python Async Programming (Deep Dive - Zero to Understanding)

# Ye topic thoda confusing lagta hai shuru me, isliye hum
# BILKUL BASICS se, step by step, bina kuch skip kiye samjhenge.
# Pehle samjhenge "Async kyu chahiye", fir "kaise kaam karta hai",
# fir syntax, fir real examples.


# ============================================================
# PART 0: Async Programming Kyu Zaroori Hai? (Motivation)
# ============================================================

# Socho aapko 3 kaam karne hain:
# 1. Ek website se data download karna (2 seconds lagte hain)
# 2. Doosri website se data download karna (2 seconds lagte hain)
# 3. Teesri website se data download karna (2 seconds lagte hain)

# NORMAL (SYNCHRONOUS) tarika:
# Task 1 -> wait 2 sec -> Task 2 -> wait 2 sec -> Task 3 -> wait 2 sec
# TOTAL TIME = 6 seconds (ek ke baad ek, sequentially)

# ASYNC tarika:
# Teeno tasks ek sath "shuru" karo. Jab Task 1 "wait" kar raha hota hai
# (network response ka), tab tak Task 2 shuru kar do. Jab Task 2 bhi
# "wait" kar raha ho, Task 3 shuru kar do.
# TOTAL TIME = lagbhag 2 seconds (kyunki sab EK SATH wait kar rahe hain)

# ISI WAJAH SE async programming I/O-bound tasks (network calls,
# file reading, database queries, API calls) ke liye BAHUT FAST hota hai.


# ============================================================
# PART 1: Synchronous vs Asynchronous vs Multithreading - Difference
# ============================================================

# SYNCHRONOUS (Normal code)
# -------------------------
# - Ek line khatam hone ke baad hi agli line chalti hai
# - Agar koi line "wait" kar rahi hai (jaise time.sleep()), to POORA
#   program ruk jata hai, kuch aur nahi ho sakta

# MULTITHREADING
# --------------
# - Multiple threads (OS level) banate hain
# - OS khud decide karta hai kaunsa thread kab chalega
# - Threads ke beech switch karna "OS" karta hai (heavier)
# - GIL ki wajah se ek time pe ek hi thread Python code chalata hai

# ASYNCHRONOUS (asyncio)
# -----------------------
# - SIRF EK THREAD me chalta hai (single-threaded!)
# - "Cooperative multitasking" - matlab tasks khud decide karte hain
#   ki kab "pause" hona hai (await use karke) aur control chhodna hai
# - Bahut LIGHTWEIGHT hota hai threads ke comparison me
#   (hazaaron async tasks ek sath chala sakte hain, lekin threads
#   itne zyada banana practically mushkil hota hai)

# SIMPLE RULE:
# - CPU-bound heavy calculation      -> Multiprocessing
# - I/O-bound, thoda sa kaam          -> Threading
# - I/O-bound, HAZAARON tasks ek sath -> Asyncio (best choice)


# ============================================================
# PART 2: Blocking vs Non-Blocking Calls
# ============================================================

# BLOCKING call:
# Jab tak wo operation khatam nahi hota, program AAGE nahi badhta.
# Example: time.sleep(2) - poora program 2 second ke liye RUK jata hai

import time

print("Start")
time.sleep(2)     # BLOCKING - program yaha 2 sec ruk jata hai
print("2 second baad")

# Output:
# Start
# (2 second ka wait)
# 2 second baad


# NON-BLOCKING call (async version):
# Jab operation "wait" kar raha hota hai, to program us waqt
# KUCH AUR kaam kar sakta hai (control kisi doosre task ko de sakta hai)

import asyncio

async def demo():
    print("Start")
    await asyncio.sleep(2)   # NON-BLOCKING - is dauraan doosra kaam ho sakta hai
    print("2 second baad")

asyncio.run(demo())

# Output (isolated me same dikhega, lekin difference tab pata chalega
# jab multiple async functions ek sath chalenge - aage dekhenge)


# ============================================================
# PART 3: Coroutine Kya Hai? (async def)
# ============================================================

# Coroutine ek SPECIAL FUNCTION hai jo "async def" se define hota hai.
# Normal function call karne se turant execute hota hai aur value return hoti hai.
# Coroutine call karne se ek "coroutine OBJECT" milta hai - 
# ACTUAL CODE turant execute NAHI hota, use "await" ya "asyncio.run()"
# se explicitly chalana padta hai.

async def say_hello():
    print("Hello!")

result = say_hello()
print(result)   
# Output: <coroutine object say_hello at 0x...>
# NOTE: "Hello!" print NAHI hua! Kyunki coroutine sirf CALL karne se
# execute nahi hota - use "run" karna padta hai.

# Sahi tarika:
import asyncio

async def say_hello():
    print("Hello!")

asyncio.run(say_hello())
# Output: Hello!
# Ab "Hello!" print hua, kyunki asyncio.run() ne coroutine ko
# actually EXECUTE kiya (event loop ke through)


# ============================================================
# PART 4: Event Loop - Async Programming Ka DIL (Heart)
# ============================================================

# Event Loop ek "manager" hai jo:
# 1. Sabhi async tasks ko track karta hai
# 2. Decide karta hai kaunsa task kab chalega
# 3. Jab ek task "await" pe pahunchta hai (wait karna hai), to
#    Event Loop us task ko PAUSE karke DOOSRE task ko CHALATA hai
# 4. Jab wo pehla task ka wait khatam ho jata hai, to Event Loop
#    use wapas RESUME kar deta hai
#
# Isse EK HI THREAD me MULTIPLE tasks "parallel jaisa" feel hote hain,
# jabki actually wo EK EK karke, turn-by-turn chal rahe hote hain -
# bas jab bhi koi task "wait" karta hai, dusre ko chance mil jata hai.

# asyncio.run() internally ek EVENT LOOP create karta hai,
# usme coroutine ko run karta hai, aur khatam hone pe loop close kar deta hai.


#                     EVENT LOOP
#                         |
#      +------------------+-------------------+
#      |                  |                   |
#   Task 1            Task 2              Task 3
#  (await pe wait)   (chal raha hai)    (queue me wait kar raha)
#
# Jaise hi Task 2 bhi "await" pe pahunchega, Event Loop check karega
# ki Task 1 ka wait khatam hua ya nahi, aur usi hisaab se switch karega.


# ============================================================
# PART 5: await Keyword Samjho
# ============================================================

# "await" sirf coroutine ke ANDAR use hota hai.
# await ka matlab: "Is operation ke khatam hone ka wait karo,
# lekin is dauraan Event Loop ko doosre kaam karne do"

async def make_coffee():
    print("Coffee banana shuru...")
    await asyncio.sleep(3)     # 3 second ka "wait" (jaise coffee machine chal rahi hai)
    print("Coffee ready!")

asyncio.run(make_coffee())

# Output:
# Coffee banana shuru...
# (3 second ka wait, lekin is dauraan agar doosre tasks hote to wo chal sakte the)
# Coffee ready!


# ============================================================
# PART 6: Multiple Coroutines - SEQUENTIAL (Galat Tarika)
# ============================================================

# Agar hum "await" ko ek ke baad ek call karein, to wo SEQUENTIALLY
# chalega - koi speed benefit nahi milega! Ye COMMON MISTAKE hai.

import asyncio
import time

async def download_file(name, seconds):
    print(f"{name} download shuru...")
    await asyncio.sleep(seconds)
    print(f"{name} download complete!")

async def main():
    start = time.time()
    await download_file("File1", 2)
    await download_file("File2", 2)
    await download_file("File3", 2)
    end = time.time()
    print(f"Total time: {end - start:.2f} seconds")

asyncio.run(main())

# Output:
# File1 download shuru...
# File1 download complete!
# File2 download shuru...
# File2 download complete!
# File3 download shuru...
# File3 download complete!
# Total time: 6.00 seconds     <- GALAT APPROACH! Koi speed benefit nahi mila
#
# Kyunki har "await" apne aap khatam hone ka wait kar raha hai,
# TABHI agla shuru ho raha hai - bilkul SYNCHRONOUS jaisa hi ho gaya!


# ============================================================
# PART 7: Multiple Coroutines - CONCURRENT (Sahi Tarika) - asyncio.gather()
# ============================================================

# asyncio.gather() multiple coroutines ko EK SATH (concurrently)
# chalata hai. Ye Event Loop ko batata hai: "In sabko ek sath
# manage karo, jab jo wait kar raha ho, dusre ko chance do."

import asyncio
import time

async def download_file(name, seconds):
    print(f"{name} download shuru...")
    await asyncio.sleep(seconds)
    print(f"{name} download complete!")

async def main():
    start = time.time()
    await asyncio.gather(
        download_file("File1", 2),
        download_file("File2", 2),
        download_file("File3", 2)
    )
    end = time.time()
    print(f"Total time: {end - start:.2f} seconds")

asyncio.run(main())

# Output:
# File1 download shuru...
# File2 download shuru...
# File3 download shuru...
# File1 download complete!
# File2 download complete!
# File3 download complete!
# Total time: 2.00 seconds     <- SAHI APPROACH! Sab ek sath chale

# Dekho - saare "download shuru" pehle print hue (kyunki sab tasks
# turant start ho gaye), aur teeno 2 second baad khatam hue -
# TOTAL sirf 2 second laga (6 second nahi), kyunki wo concurrently chale.


# ============================================================
# PART 8: asyncio.create_task() - Task Banana aur Background me Chalana
# ============================================================

# create_task() coroutine ko turant "schedule" kar deta hai
# Event Loop me chalne ke liye, bina turant await kiye.
# Isse hum task ko "start" karke, beech me kuch aur kaam kar sakte hain,
# aur BAAD me uska result "await" kar sakte hain.

import asyncio

async def background_task():
    print("Background task shuru...")
    await asyncio.sleep(2)
    print("Background task complete!")
    return "Background Result"

async def main():
    task = asyncio.create_task(background_task())   # Task turant schedule ho gaya

    print("Main function kuch aur kaam kar raha hai...")
    await asyncio.sleep(1)
    print("Main function ka kaam khatam")

    result = await task     # Ab background task ka result lena hai
    print("Result mila:", result)

asyncio.run(main())

# Output:
# Background task shuru...
# Main function kuch aur kaam kar raha hai...
# Main function ka kaam khatam
# Background task complete!
# Result mila: Background Result


# ============================================================
# PART 9: gather() vs create_task() - Kab Kya Use Karein
# ============================================================

# asyncio.gather(coro1, coro2, ...)
#   -> Jab humein SAARE coroutines ka result EK SATH chahiye
#   -> Simple aur direct hai multiple tasks ek sath run karne ke liye

# asyncio.create_task(coro)
#   -> Jab humein task ko IMMEDIATELY schedule karna hai,
#      lekin uska result BAAD me use karna hai
#   -> Zyada control milta hai (task ko cancel bhi kar sakte hain)


# ============================================================
# PART 10: Real-World Example 1 - Multiple API Calls Simulate Karna
# ============================================================

import asyncio
import time

async def fetch_data(api_name, delay):
    print(f"[{api_name}] Request bheja gaya...")
    await asyncio.sleep(delay)   # Network call simulate kar rahe hain
    print(f"[{api_name}] Response mil gaya!")
    return f"{api_name} ka data"

async def main():
    start = time.time()

    results = await asyncio.gather(
        fetch_data("Weather API", 2),
        fetch_data("News API", 3),
        fetch_data("Currency API", 1)
    )

    print("Sabhi results:", results)
    print(f"Total time: {time.time() - start:.2f} seconds")

asyncio.run(main())

# Output:
# [Weather API] Request bheja gaya...
# [News API] Request bheja gaya...
# [Currency API] Request bheja gaya...
# [Currency API] Response mil gaya!     (1 sec baad, sabse pehle khatam)
# [Weather API] Response mil gaya!      (2 sec baad)
# [News API] Response mil gaya!         (3 sec baad)
# Sabhi results: ['Weather API ka data', 'News API ka data', 'Currency API ka data']
# Total time: 3.00 seconds     (SABSE LAMBE task jitna time laga, sum nahi)


# ============================================================
# PART 11: Real-World Example 2 - Async Web Scraping (Concept, aiohttp)
# ============================================================

# NOTE: requests library async NAHI hai (blocking hai),
# isliye async HTTP calls ke liye "aiohttp" library use hoti hai.
# (pip install aiohttp)

# import aiohttp
# import asyncio
#
# async def fetch(session, url):
#     async with session.get(url) as response:
#         return await response.text()
#
# async def main():
#     urls = ["https://example.com", "https://example.org"]
#     async with aiohttp.ClientSession() as session:
#         tasks = [fetch(session, url) for url in urls]
#         results = await asyncio.gather(*tasks)
#         print("Saari pages fetch ho gayi!")
#
# asyncio.run(main())

# Ye pattern REAL projects me bahut use hota hai jab
# hazaaron URLs se data fetch karna ho - synchronous approach me
# ye ghanto lagta, async me minutes me ho jata hai.


# ============================================================
# PART 12: try/except with async - Error Handling
# ============================================================

import asyncio

async def risky_task():
    await asyncio.sleep(1)
    raise ValueError("Kuch galat ho gaya!")

async def main():
    try:
        await risky_task()
    except ValueError as e:
        print("Error handle hua:", e)

asyncio.run(main())

# Output:
# Error handle hua: Kuch galat ho gaya!

# gather() ke sath multiple tasks me error handle karna:

async def safe_task():
    await asyncio.sleep(1)
    return "Safe result"

async def failing_task():
    await asyncio.sleep(1)
    raise ValueError("Ye task fail ho gaya")

async def main2():
    results = await asyncio.gather(
        safe_task(),
        failing_task(),
        return_exceptions=True    # Error ko crash karne ki jagah result me capture karo
    )
    print(results)

asyncio.run(main2())

# Output:
# ['Safe result', ValueError('Ye task fail ho gaya')]
# NOTE: return_exceptions=True lagane se ek task fail hone pe
# poora gather() crash nahi hota, error object result list me aa jata hai


# ============================================================
# PART 13: asyncio.wait_for() - Timeout Lagana
# ============================================================

# Kabhi kabhi hum chahte hain ki agar koi task bahut zyada time le raha hai,
# to use FORCE STOP kar diya jaye (timeout).

import asyncio

async def slow_task():
    await asyncio.sleep(5)
    return "Complete"

async def main():
    try:
        result = await asyncio.wait_for(slow_task(), timeout=2)
        print(result)
    except asyncio.TimeoutError:
        print("Task 2 second me complete nahi hua - Timeout!")

asyncio.run(main())

# Output:
# Task 2 second me complete nahi hua - Timeout!


# ============================================================
# PART 14: async for aur async with (Advanced but Important)
# ============================================================

# async for -> Asynchronous iterators ke sath use hota hai
# (jaise database se streaming data aa raha ho)

class AsyncCounter:
    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.current >= self.limit:
            raise StopAsyncIteration
        await asyncio.sleep(0.5)   # simulate async work
        self.current += 1
        return self.current

async def main():
    async for number in AsyncCounter(5):
        print(number)

asyncio.run(main())
# Output: 1 2 3 4 5 (har number 0.5 second ke gap ke sath)


# async with -> Asynchronous context managers ke sath use hota hai
# (jaise async database connection open/close karna)

class AsyncResource:
    async def __aenter__(self):
        print("Resource khola (async)...")
        await asyncio.sleep(1)
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        print("Resource band kiya (async)...")
        await asyncio.sleep(1)

async def main2():
    async with AsyncResource() as resource:
        print("Resource use ho raha hai...")

asyncio.run(main2())
# Output:
# Resource khola (async)...
# Resource use ho raha hai...
# Resource band kiya (async)...


# ============================================================
# PART 15: Common Mistakes (Beginners Yaha Galti Karte Hain)
# ============================================================

# MISTAKE 1: time.sleep() use karna async function ke andar
# --------------------------------------------------------
async def wrong_way():
    print("Start")
    time.sleep(2)     # GALAT! Ye poore Event Loop ko BLOCK kar deta hai
    print("End")
# Sahi: await asyncio.sleep(2) use karo


# MISTAKE 2: Coroutine ko "await" ya "asyncio.run()" ke bina call karna
# ----------------------------------------------------------------------
async def my_coroutine():
    return "Result"

# result = my_coroutine()   # GALAT! Ye sirf coroutine object dega
# print(result)             # Output: <coroutine object ...>

# Sahi:
# result = asyncio.run(my_coroutine())


# MISTAKE 3: await ko ek ke baad ek use karna jab concurrency chahiye thi
# --------------------------------------------------------------------------
# (Part 6 me already dikha chuke hain - ye speed benefit KHATAM kar deta hai)
# Sahi: asyncio.gather() ya create_task() use karo jab tasks parallel chahiye


# ============================================================
# PART 16: Async vs Threading vs Multiprocessing - FINAL Summary
# ============================================================

# ASYNCIO
# -------
# - Single thread, single process
# - Best for: HAZAARON I/O-bound tasks (network calls, API requests)
# - Lightweight, kam memory
# - Code me "await" explicitly likhna padta hai har jagah
# - CPU-bound tasks ke liye USELESS hai (koi benefit nahi)

# THREADING
# ---------
# - Multiple threads, same process, same memory
# - Best for: THODE I/O-bound tasks, existing blocking libraries ke sath
# - GIL ki wajah se CPU-bound tasks me benefit nahi
# - Race conditions ka risk (Lock chahiye)

# MULTIPROCESSING
# ----------------
# - Multiple processes, alag memory
# - Best for: CPU-bound heavy calculations
# - True parallelism (GIL bypass)
# - Heavy hai, data sharing complex hai


# ============================================================
# Quick Comparison
# ============================================================

# async def          -> Coroutine function define karta hai
# await               -> Kisi coroutine/task ke complete hone ka wait karta hai
#                        (bina poore program ko block kiye)
# asyncio.run()       -> Event loop start karke coroutine chalata hai
# asyncio.sleep()     -> Non-blocking sleep (asli kaam ka simulation)
# asyncio.gather()    -> Multiple coroutines ko concurrently chalata hai
# asyncio.create_task() -> Coroutine ko turant schedule karta hai (background me)
# asyncio.wait_for()  -> Timeout ke sath coroutine chalata hai
# async for / async with -> Async iterators/context managers ke liye


# ============================================================
# Most Important Concepts Summary
# ============================================================

#                  Async Programming
#                          |
#          +---------------+----------------+
#          |                |                |
#    Event Loop         Coroutines        Concurrency Tools
#    (Manager)          (async def)       (gather, create_task)
#          |                |                |
#    Task Switching     await keyword    Run many tasks
#    on wait/await      (pause & wait)   at the same time


# ============================================================
# Quick Revision
# ============================================================

# Coroutine
#     -> async def se banaya gaya special function
#
# Event Loop
#     -> Manager jo decide karta hai kaunsa task kab chalega
#
# await
#     -> Kisi operation ke khatam hone ka wait karna, bina block kiye
#
# asyncio.run()
#     -> Event loop start karke main coroutine chalana
#
# asyncio.gather()
#     -> Multiple coroutines ko CONCURRENTLY chalana
#
# asyncio.create_task()
#     -> Coroutine ko background me schedule karna
#
# Blocking vs Non-blocking
#     -> Blocking = poora program ruk jata hai
#        Non-blocking = wait karte waqt doosra kaam ho sakta hai


# ============================================================
# Easy Memory Trick
# ============================================================

# async def        -> "SPECIAL PAUSABLE FUNCTION"
# await             -> "WAIT BUT DON'T BLOCK OTHERS"
# Event Loop        -> "TRAFFIC MANAGER"
# asyncio.gather()  -> "RUN ALL TOGETHER"
# asyncio.sleep()   -> "FAKE WAIT (non-blocking)"
# create_task()     -> "START NOW, CHECK RESULT LATER"