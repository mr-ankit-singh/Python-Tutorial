# File Handling


# File Handling Definition
# File Handling ka matlab hai program ke through files ko create, open,
# read, write, append aur close/manage karna.
#
# Simple words:
# File Handling → "Program ke through file ke data ko manage karna."
#
# Python me File Handling ke liye mainly open() function aur file modes
# jaise r, w, a, x ka use hota hai.


# File kya hoti hai?
# File ek container hoti hai jisme data permanently store kiya ja sakta hai.
#
# Examples:
# → .txt
# → .csv
# → .json
# → .log
# → .py
#
# Variable ka data generally RAM me hota hai, jabki file me save kiya
# data program close hone ke baad bhi available reh sakta hai.


# File Handling ki zarurat kyu hoti hai?
#
# 1. Data ko permanently store karne ke liye
# 2. Existing data read karne ke liye
# 3. New data write karne ke liye
# 4. Existing data append/update karne ke liye
# 5. Files create aur delete karne ke liye
# 6. Logs maintain karne ke liye
# 7. Configuration/data files manage karne ke liye
# 8. CSV/JSON jaise data ke saath kaam karne ke liye


# File Handling ka Basic Flow
#
# Open → Perform Operation → Close
#
# 1. File open karo
# 2. Read/Write operation karo
# 3. File close karo


# 1. open() Function
# open() function file ko open karne ke liye use hota hai.
# Syntax:
# open(file, mode)

file = open("data.txt", "r")
# "data.txt" → File name/path
# "r"        → Read mode


# 2. File Modes
# r  → Read
# w  → Write
# a  → Append
# x  → Create
# b  → Binary
# t  → Text
# +  → Read + Write
#
# Common combinations:
#
# rb → Read Binary
# wb → Write Binary
# ab → Append Binary
# r+ → Read + Write
# w+ → Write + Read
# a+ → Append + Read
# x+ → Create + Read + Write


# 3. "r" Read Mode
# "r" mode file ko read karne ke liye use hota hai.
# Syntax:
# file = open("data.txt", "r")
# Important:
# → File exist nahi karti hai to FileNotFoundError aa sakta hai.
# → Existing file ko read karne ke liye use hota hai.

file = open("data.txt", "r")
data = file.read()
print(data)
file.close()


# 4. "w" Write Mode
# "w" mode file me data write karne ke liye use hota hai.
# Syntax:
# file = open("data.txt", "w")
# Important:
# → File exist nahi karti to create ho sakti hai.
# → Existing file ka content overwrite/truncate ho sakta hai.

file = open("data.txt", "w")
file.write("Hello Python")
file.close()


# 5. "a" Append Mode
# "a" mode existing file ke end me data add karta hai.
# Syntax:
# file = open("data.txt", "a")

file = open("data.txt", "a")
file.write("\nNew Content")
file.close()
# Existing content normally preserve rehta hai.


# 6. "x" Create Mode
# "x" mode new file create karne ke liye use hota hai.
# Syntax:
# file = open("new.txt", "x")
# Important:
# → File already exist karti hai to FileExistsError aa sakta hai.

file = open("new.txt", "x")
file.write("New file created")
file.close()


# 7. "b" Binary Mode
# Binary mode binary data ke saath kaam karta hai.
# Examples:
# → Images
# → Audio
# → Video
# → PDF

file = open("image.jpg", "rb")
data = file.read()
file.close()


# 8. "t" Text Mode
# Text mode text files ke liye use hota hai.
# Ye default mode hota hai.

file = open("data.txt", "rt")

# Usually:
file = open("data.txt", "r")


# 9. "+" Read + Write Mode
# "+" ka use reading aur writing dono ke liye hota hai.
# r+ → Read + Write
# w+ → Write + Read
# a+ → Append + Read

file = open("data.txt", "r+")
data = file.read()
file.write("New Data")
file.close()


# 10. read() Method
# read() method file ka content read karta hai.
# Syntax:
# file.read()

with open("data.txt", "r") as file:
    data = file.read()
    print(data)

# Specific characters:
data = file.read(5) # → First 5 characters read karega.


# 11. readline() Method
# readline() ek time par ek line read karta hai.
# Syntax:
# file.readline()

with open("data.txt", "r") as file:
    line1 = file.readline()
    line2 = file.readline()

    print(line1)
    print(line2)


# 12. readlines() Method
# readlines() file ki lines ko list ke form me return karta hai.

with open("data.txt", "r") as file:
    lines = file.readlines()
    print(lines)

# Example:
# ["Python\n", "JavaScript\n", "React\n"]


# read() vs readline() vs readlines()
# read()        → Complete content/string
# readline()    → One line
# readlines()   → Lines ki list


# 13. write() Method
# write() file me string write karta hai.
# Syntax:
# file.write(data)


with open("data.txt", "w") as file:
    file.write("Hello Python")

# Important: write() normally string expect karta hai.


# 14. Multiple Lines using write()

with open("data.txt", "w") as file:
    file.write("Line 1\n")
    file.write("Line 2\n")
    file.write("Line 3\n")


# 15. writelines() Method
#
# writelines() strings ke iterable ko file me write karta hai.
#
# Example:
#
# lines = ["Python\n", "JavaScript\n", "React\n"]
#
# with open("skills.txt", "w") as file:
#     file.writelines(lines)
#
# Important:
# writelines() automatically newline add nahi karta.


# 16. close() Method
#
# close() file ko close karne ke liye use hota hai.
#
# Syntax:
#
# file.close()
#
# Example:
#
# file = open("data.txt", "r")
# data = file.read()
# print(data)
# file.close()


# 17. with Statement
#
# Python me file handle karne ka recommended way "with" statement hai.
#
# Syntax:
#
# with open("data.txt", "r") as file:
#     data = file.read()
#
# with block complete hone ke baad file automatically close ho jati hai.
#
# Example:
#
# with open("data.txt", "r", encoding="utf-8") as file:
#     print(file.read())


# with Statement ke Advantages
#
# 1. File automatically close hoti hai.
# 2. Code clean aur readable hota hai.
# 3. Resource management better hota hai.
# 4. Exception aane par bhi cleanup safely handle hota hai.


# 18. File Pointer / Cursor
#
# File ke andar current position ko file pointer/cursor kaha ja sakta hai.
#
# Example:
#
# with open("data.txt", "r") as file:
#     print(file.read(5))
#     print(file.read(5))
#
# Second read current pointer position se continue karega.


# 19. tell() Method
#
# tell() current file pointer position return karta hai.
#
# Example:
#
# with open("data.txt", "r") as file:
#     print(file.tell())
#     file.read(5)
#     print(file.tell())


# 20. seek() Method
#
# seek() file pointer ko specified position par move karta hai.
#
# Syntax:
#
# file.seek(position)
#
# Example:
#
# with open("data.txt", "r") as file:
#     print(file.read(5))
#     file.seek(0)
#     print(file.read(5))
#
# seek(0) pointer ko beginning par le jata hai.


# 21. File Encoding
#
# Encoding characters ko bytes me represent karne ka method hai.
#
# Text files ke saath encoding specify karna useful hai.
#
# Example:
#
# with open("data.txt", "r", encoding="utf-8") as file:
#     data = file.read()


# 22. File Handling with for Loop
#
# File object iterable hota hai.
#
# Example:
#
# with open("data.txt", "r") as file:
#     for line in file:
#         print(line, end="")
#
# Large files ke liye line-by-line processing useful ho sakti hai.


# 23. strip() with File Lines
#
# File lines ke end me "\n" ho sakta hai.
#
# Example:
#
# with open("data.txt", "r") as file:
#     for line in file:
#         print(line.strip())


# 24. File Attributes
#
# name
# → File ka name/path
#
# mode
# → File kis mode me open hai
#
# closed
# → File closed hai ya nahi
#
# Example:
#
# file = open("data.txt", "r")
# print(file.name)
# print(file.mode)
# print(file.closed)
# file.close()
# print(file.closed)


# 25. Exception Handling with File Handling
#
# File operations me exceptions aa sakti hain.
#
# Example:
#
# try:
#     with open("missing.txt", "r") as file:
#         print(file.read())
# except FileNotFoundError:
#     print("File not found.")
#
# Common file-related exceptions:
# → FileNotFoundError
# → FileExistsError
# → PermissionError
# → OSError


# 26. FileNotFoundError
#
# Jab required file exist nahi karti hai tab FileNotFoundError aa sakti hai.
#
# Example:
#
# try:
#     with open("missing.txt", "r") as file:
#         print(file.read())
# except FileNotFoundError:
#     print("File does not exist.")


# 27. FileExistsError
#
# "x" mode me existing file create karne par FileExistsError aa sakti hai.
#
# Example:
#
# try:
#     with open("data.txt", "x") as file:
#         file.write("Hello")
# except FileExistsError:
#     print("File already exists.")


# 28. PermissionError
#
# Agar program ke paas file access karne ki permission nahi hai to
# PermissionError aa sakti hai.
#
# Example:
#
# try:
#     with open("protected.txt", "r") as file:
#         print(file.read())
# except PermissionError:
#     print("Permission denied.")


# 29. Binary File Read/Write
#
# Read Binary:
#
# with open("image.jpg", "rb") as file:
#     data = file.read()
#
# Write Binary:
#
# with open("copy.jpg", "wb") as file:
#     file.write(data)


# 30. Copy Large File using Chunks
#
# Large file ko ek saath memory me load karne ke bajay chunks me copy
# karna better ho sakta hai.
#
# Example:
#
# with open("source.bin", "rb") as source:
#     with open("copy.bin", "wb") as target:
#         while True:
#             chunk = source.read(4096)
#             if not chunk:
#                 break
#             target.write(chunk)


# 31. File Existence Check
#
# os.path.exists() se check kar sakte hain ki path exist karta hai ya nahi.
#
# Example:
#
# import os
#
# if os.path.exists("data.txt"):
#     print("File exists.")
# else:
#     print("File does not exist.")


# 32. Check File / Directory
#
# os.path.isfile() → Path file hai ya nahi
# os.path.isdir()  → Path directory hai ya nahi
#
# Example:
#
# import os
#
# print(os.path.isfile("data.txt"))
# print(os.path.isdir("data"))


# 33. Delete a File
#
# os.remove() file delete karne ke liye use hota hai.
#
# Example:
#
# import os
#
# if os.path.exists("data.txt"):
#     os.remove("data.txt")
#     print("File deleted.")


# 34. Rename a File
#
# os.rename() file ka name change karne ke liye use hota hai.
#
# Example:
#
# import os
#
# os.rename("old.txt", "new.txt")


# 35. Current Working Directory
#
# os.getcwd() current working directory return karta hai.
#
# Example:
#
# import os
#
# print(os.getcwd())


# 36. pathlib Module
#
# pathlib modern way me files aur paths handle karne ke liye useful hai.
#
# Example:
#
# from pathlib import Path
#
# path = Path("data.txt")
# print(path.exists())


# 37. pathlib se Read
#
# Example:
#
# from pathlib import Path
#
# path = Path("data.txt")
# data = path.read_text(encoding="utf-8")
# print(data)


# 38. pathlib se Write
#
# Example:
#
# from pathlib import Path
#
# path = Path("data.txt")
# path.write_text("Hello Python", encoding="utf-8")


# 39. r+ Mode
#
# r+ → Read + Write
#
# Important:
# → File generally exist karni chahiye.
# → Existing content automatically truncate nahi hota.
#
# Example:
#
# with open("data.txt", "r+", encoding="utf-8") as file:
#     data = file.read()
#     print(data)


# 40. w+ Mode
#
# w+ → Write + Read
#
# Important:
# → File create ho sakti hai.
# → Existing content truncate/overwrite ho sakta hai.
#
# Example:
#
# with open("data.txt", "w+", encoding="utf-8") as file:
#     file.write("Hello")
#     file.seek(0)
#     print(file.read())


# 41. a+ Mode
#
# a+ → Append + Read
#
# Example:
#
# with open("data.txt", "a+", encoding="utf-8") as file:
#     file.write("\nNew Data")
#     file.seek(0)
#     print(file.read())


# 42. x+ Mode
#
# x+ → Create + Read + Write
#
# Example:
#
# try:
#     with open("new.txt", "x+", encoding="utf-8") as file:
#         file.write("Hello")
#         file.seek(0)
#         print(file.read())
# except FileExistsError:
#     print("File already exists.")


# 43. CSV File
#
# CSV → Comma-Separated Values
#
# CSV files tabular data store karne ke liye commonly use hoti hain.
#
# Example:
#
# name,age
# Ankit,25
# Rahul,24


# 44. Writing CSV File
#
# Example:
#
# import csv
#
# rows = [
#     ["name", "age"],
#     ["Ankit", 25],
#     ["Rahul", 24]
# ]
#
# with open("students.csv", "w", newline="", encoding="utf-8") as file:
#     writer = csv.writer(file)
#     writer.writerows(rows)


# 45. Reading CSV File
#
# Example:
#
# import csv
#
# with open("students.csv", "r", newline="", encoding="utf-8") as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)


# 46. JSON File
#
# JSON → JavaScript Object Notation
#
# JSON structured data store/exchange karne ke liye commonly use hota hai.
#
# Python me json module use hota hai.


# 47. Writing JSON File
#
# Example:
#
# import json
#
# data = {
#     "name": "Ankit",
#     "skills": ["Python", "React"]
# }
#
# with open("data.json", "w", encoding="utf-8") as file:
#     json.dump(data, file, indent=4)


# 48. Reading JSON File
#
# Example:
#
# import json
#
# with open("data.json", "r", encoding="utf-8") as file:
#     data = json.load(file)
#
# print(data)


# 49. JSON vs Dictionary
#
# Python Dictionary:
# → Python program ke andar data structure.
#
# JSON:
# → Text-based data format.
#
# json.dump()
# → Python object → JSON file
#
# json.load()
# → JSON file → Python object


# 50. File Handling with Functions
#
# File operations ko functions me separate karna code ko reusable banata hai.
#
# Example:
#
# def read_file(filename):
#     with open(filename, "r", encoding="utf-8") as file:
#         return file.read()
#
# print(read_file("data.txt"))


# 51. Write Function
#
# Example:
#
# def write_file(filename, data):
#     with open(filename, "w", encoding="utf-8") as file:
#         file.write(data)
#
# write_file("data.txt", "Hello Python")


# 52. Append Function
#
# Example:
#
# def append_file(filename, data):
#     with open(filename, "a", encoding="utf-8") as file:
#         file.write(data)
#
# append_file("data.txt", "\nNew Data")


# 53. Real-World Example
#
# User se name lena aur file me save karna.
#
# name = input("Enter your name: ")
#
# with open("user.txt", "w", encoding="utf-8") as file:
#     file.write(name)
#
# print("Name saved successfully.")


# 54. Real-World Example: Search in File
#
# keyword = "Python"
#
# with open("data.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         if keyword in line:
#             print(line.strip())


# 55. Important Points
#
# 1. open() file ko open karta hai.
# 2. r mode read ke liye use hota hai.
# 3. w mode write/overwrite ke liye use hota hai.
# 4. a mode append ke liye use hota hai.
# 5. x mode new file create karne ke liye use hota hai.
# 6. b binary mode ke liye use hota hai.
# 7. t text mode ke liye use hota hai.
# 8. + read/write combination ke liye use hota hai.
# 9. read() complete content read kar sakta hai.
# 10. readline() ek line read karta hai.
# 11. readlines() lines ki list return karta hai.
# 12. write() string write karta hai.
# 13. writelines() strings ke iterable ko write karta hai.
# 14. close() file ko close karta hai.
# 15. with open() recommended approach hai.
# 16. tell() current pointer position batata hai.
# 17. seek() pointer position change karta hai.
# 18. FileNotFoundError missing file par aa sakti hai.
# 19. FileExistsError existing file ke saath x mode me aa sakti hai.
# 20. PermissionError permission problem par aa sakti hai.
# 21. Binary files ke liye rb/wb use karein.
# 22. Text files ke liye encoding="utf-8" useful hai.
# 23. Large files ko line-by-line/chunks me process karna useful hai.
# 24. pathlib modern path handling ke liye useful hai.
# 25. CSV ke liye csv module aur JSON ke liye json module use hota hai.


# 56. Quick Syntax Revision
#
# Read:
#
# with open("data.txt", "r", encoding="utf-8") as file:
#     data = file.read()
#
#
# Write:
#
# with open("data.txt", "w", encoding="utf-8") as file:
#     file.write("Hello")
#
#
# Append:
#
# with open("data.txt", "a", encoding="utf-8") as file:
#     file.write("\nHello")
#
#
# Read Line:
#
# with open("data.txt", "r", encoding="utf-8") as file:
#     line = file.readline()
#
#
# Read Lines:
#
# with open("data.txt", "r", encoding="utf-8") as file:
#     lines = file.readlines()
#
#
# Create:
#
# with open("new.txt", "x", encoding="utf-8") as file:
#     file.write("New File")


# File Modes Quick Revision
#
# r   → Read
# w   → Write / Overwrite
# a   → Append
# x   → Create
# rb  → Read Binary
# wb  → Write Binary
# ab  → Append Binary
# r+  → Read + Write
# w+  → Write + Read
# a+  → Append + Read
# x+  → Create + Read + Write


# Final Summary
#
# File Handling:
# → Files ko programmatically create, read, write, append aur manage
#   karne ka process hai.
#
# Main Function:
# open()
#
# Main Modes:
# r → Read
# w → Write
# a → Append
# x → Create
# b → Binary
# t → Text
# + → Read + Write
#
# Main Methods:
# read()
# readline()
# readlines()
# write()
# writelines()
# seek()
# tell()
# close()
#
# Recommended:
#
# with open("data.txt", "r", encoding="utf-8") as file:
#     data = file.read()
#
# Interview Line:
# "File handling is the process of creating, opening, reading, writing,
# appending, and managing files programmatically."
