# Pathlib Module

# pathlib Python ka built-in module hai jo files aur directories ke paths
# ke saath kaam karne ke liye use hota hai.

# pathlib ke through hum:
# → File/folder ka path create kar sakte hain.
# → File/folder exist karta hai ya nahi check kar sakte hain.
# → Files read/write kar sakte hain.
# → Directory create/delete kar sakte hain.
# → Files search kar sakte hain.
# → Path ki information access kar sakte hain.

# pathlib ka main class: → Path

# Import:
from pathlib import Path


# Simple words:
# pathlib → "Files aur folders ke paths ko easily handle karne ka modern
#             Python module."


# pathlib ka main advantage:
# → Windows, Linux aur macOS ke paths ko platform-independent way me handle
#   karna easy hota hai.

# 1. Path Object Create Karna
# Path() ka use path object create karne ke liye hota hai.
# Syntax: Path("path")

from pathlib import Path
file_path = Path("data.txt")
print(file_path)        # Output: data.txt

# Path object string jaisa simple path nahi hota.
# Ye path ke saath different operations perform karne ke methods aur
# properties provide karta hai.


# 2. Current Working Directory
# Path.cwd() current working directory return karta hai.
# → Wo directory jahan se Python program execute ho raha hai.
# Syntax: Path.cwd()

from pathlib import Path
current_path = Path.cwd()
print(current_path)     # Output: D:\Learning\Language\Python\Fast Revision



# 3. Home Directory
# Path.home() current user ki home directory return karta hai.
# Syntax: Path.home()

from pathlib import Path
home_path = Path.home()
print(home_path)    # Output: C:\Users\Ankit


# 4. Relative Path
# Relative path current working directory ke according define hota hai.
# Example: data.txt , files/data.txt , images/photo.jpg

from pathlib import Path
relative_path = Path("files/data.txt")
print(relative_path)

# Relative path kisi fixed drive/root se start nahi hota.


# 5. Absolute Path
# Absolute path complete location represent karta hai.
# Example: C:\Users\Ankit\Python\data.txt

from pathlib import Path
absolute_path = Path.cwd() / "data.txt"
print(absolute_path)

# Absolute path complete location provide karta hai.


# 6. Path Join Karna
# pathlib me paths join karne ke liye '/' operator use kar sakte hain.
# Syntax: Path("folder") / "file.txt"

from pathlib import Path
folder = Path("documents")
file = folder / "data.txt"
print(file)

# Output: documents\data.txt
# Linux/macOS: documents/data.txt

# Multiple paths bhi join kar sakte hain:
path = Path("project") / "data" / "files" / "data.txt"
print(path)


# 7. Path Name
# .name property path ke last part ka naam return karti hai.

from pathlib import Path
path = Path("documents/data.txt")
print(path.name)    # Output: data.txt


# 8. File Stem
# .stem file name ko extension ke bina return karta hai.

from pathlib import Path
path = Path("documents/data.txt")
print(path.stem)    # Output: data


# 9. File Suffix
# .suffix file ka extension return karta hai.

from pathlib import Path
path = Path("documents/data.txt")
print(path.suffix)  # Output: .txt


# 10. Parent Directory
# .parent path ki immediate parent directory return karta hai.

from pathlib import Path
path = Path("documents/data.txt")
print(path.parent)  # Output: documents


# 11. Parents
# .parents se path ki parent directories ko access kar sakte hain.

from pathlib import Path
path = Path("project/data/files/data.txt")
print(path.parents[0])  # project/data/files
print(path.parents[1])  # project/data
print(path.parents[2])  # project


# 12. Path Parts
# .parts path ko individual components me divide karta hai.

from pathlib import Path
path = Path("project/data/files/data.txt")
print(path.parts)   # Output: ('project', 'data', 'files', 'data.txt')


# 13. Check Path Exists
# .exists() check karta hai ki given file ya directory exist karti hai ya nahi.
# Return:
# Agar data.txt exist karti hai → True
# Agar exist nahi karti → False

from pathlib import Path
path = Path("data.txt")
print(path.exists())


# 14. Check File
# .is_file() check karta hai ki path ek file hai ya nahi.
from pathlib import Path
path = Path("data.txt")
if path.is_file():
    print("It is a file.")
else:
    print("It is not a file.")


# 15. Check Directory
# .is_dir() check karta hai ki path ek directory hai ya nahi.
from pathlib import Path
path = Path("documents")
if path.is_dir():
    print("It is a directory.")
else:
    print("It is not a directory.")


# 16. Create an Empty File
# .touch() new empty file create karta hai.
# Syntax:
# Path("file.txt").touch()
from pathlib import Path
file_path = Path("data.txt")
file_path.touch()
print("File created.")

# Agar file already exist karti hai to touch() normally file ko recreate
# nahi karta.


# 17. Write Text to File
# .write_text() file me text write karta hai.
# Syntax:
# Path("file.txt").write_text("text")

from pathlib import Path
file_path = Path("data.txt")
file_path.write_text("Hello Python")
print("Data written successfully.")

# Important:
# write_text() existing content ko replace/overwrite kar sakta hai.


# 18. Read Text from File
# .read_text() file ka complete text read karta hai.
# Syntax:
# Path("file.txt").read_text()

from pathlib import Path
file_path = Path("data.txt")
data = file_path.read_text()
print(data)


# 19. Encoding ke saath Read Karna
# Unicode text ke liye encoding specify karna useful hota hai.
from pathlib import Path
file_path = Path("data.txt")
data = file_path.read_text(encoding="utf-8")
print(data)


# 20. Encoding ke saath Write Karna
from pathlib import Path
file_path = Path("data.txt")
file_path.write_text(
    "Hello Python",
    encoding="utf-8"
)
print("Data written.")


# 21. Append Data to File
# write_text() normally existing content ko overwrite karta hai.
# Append ke liye open() ke saath "a" mode use kar sakte hain.
from pathlib import Path
file_path = Path("data.txt")
with file_path.open("a", encoding="utf-8") as file:
    file.write("\nWelcome to Python")


# 22. File Open Karna
# Path object ke through .open() use karke file open kar sakte hain.
# Syntax:
# Path("file.txt").open(mode)
from pathlib import Path
file_path = Path("data.txt")
with file_path.open("r", encoding="utf-8") as file:
    data = file.read()
print(data)


# 23. File Modes
#
# "r" → Read
# "w" → Write
# "a" → Append
# "x" → Create new file
#
# "rb" → Read binary
# "wb" → Write binary


# 24. Create Directory
# .mkdir() directory create karta hai.
# Syntax:
# Path("directory").mkdir()

from pathlib import Path
folder = Path("documents")
folder.mkdir()
print("Directory created.")

# Agar parent directory exist nahi karti to parents=True use kar sakte hain.


# 25. mkdir(parents=True)
# parents=True required parent directories ko bhi create kar deta hai.

from pathlib import Path
folder = Path("project/data/files")
folder.mkdir(parents=True, exist_ok=True)
print("Directories created.")

# exist_ok=True:
# → Agar directory already exist karti hai to exception nahi aayegi.


# 26. Directory Contents
# .iterdir() directory ke andar available files aur folders ko iterate karta hai.
from pathlib import Path
folder = Path("documents")
if folder.exists():
    for item in folder.iterdir():
        print(item)


# 27. Check File or Directory while Iterating
from pathlib import Path
folder = Path("documents")
if folder.exists():
    for item in folder.iterdir():
        if item.is_file():
            print("File:", item)
        elif item.is_dir():
            print("Directory:", item)


# 28. Delete an Empty Directory
# .rmdir() empty directory ko remove karta hai.
# Syntax:
# Path("folder").rmdir()

from pathlib import Path
folder = Path("empty_folder")
if folder.exists() and folder.is_dir():
    folder.rmdir()

# Important:
# rmdir() sirf empty directory remove karta hai.
# Non-empty directory par error aa sakti hai.


# 29. Delete a File
# .unlink() file ko delete karta hai.
# Syntax:
# Path("file.txt").unlink()
from pathlib import Path
file_path = Path("data.txt")
if file_path.exists():
    file_path.unlink()
print("File deleted.")


# 30. Rename File
# .rename() file ya directory ka naam change karta hai.
# Syntax:
# old_path.rename(new_path)

from pathlib import Path
old_path = Path("old.txt")
new_path = Path("new.txt")
if old_path.exists():
    old_path.rename(new_path)
print("Renamed successfully.")


# 31. Rename Directory
from pathlib import Path
old_folder = Path("old_folder")
new_folder = Path("new_folder")
if old_folder.exists():
    old_folder.rename(new_folder)


# 32. Replace File
# .replace() destination ko replace kar sakta hai agar wo exist karta ho.

from pathlib import Path
source = Path("source.txt")
destination = Path("destination.txt")
if source.exists():
    source.replace(destination)


# 33. Resolve Path
# .resolve() path ka absolute/normalized path return karta hai.
from pathlib import Path
path = Path("data.txt")
print(path.resolve())   #  Output: C:\Users\Ankit\Python\data.txt


# 34. Get File Size
# .stat() file/directory ki information provide karta hai.
# .stat().st_size → file size bytes me.
from pathlib import Path
file_path = Path("data.txt")
if file_path.exists() and file_path.is_file():
    size = file_path.stat().st_size
    print("File size:", size, "bytes")


# 35. File Metadata
# stat() se different information mil sakti hai.

from pathlib import Path
file_path = Path("data.txt")
if file_path.exists():
    information = file_path.stat()
    print("Size:", information.st_size)
    print("Modified:", information.st_mtime)
    print("Created/Changed:", information.st_ctime)


# 36. Glob Method
# .glob() pattern ke according files/folders search karta hai.
# Example:
# *.txt → All TXT files

from pathlib import Path
folder = Path("documents")
for file in folder.glob("*.txt"):
    print(file)


# 37. Glob with Python Files
from pathlib import Path
folder = Path("project")
for file in folder.glob("*.py"):
    print(file)


# 38. Recursive Search with rglob
# .rglob() subdirectories ke andar bhi recursively search karta hai.
# Example:
# rglob("*.py") → Project ke andar sabhi Python files.

from pathlib import Path
folder = Path("project")
for file in folder.rglob("*.py"):
    print(file)


# 39. Glob vs Rglob
# glob():
# → Current directory ke matching items search karta hai.
# rglob():
# → Current directory + all subdirectories me recursively search karta hai.

# 40. Search All Text Files Recursively
from pathlib import Path
folder = Path("project")
for file in folder.rglob("*.txt"):
    print(file)


# 41. Multiple File Types Search
# Different extensions ke liye multiple patterns use kar sakte hain.
from pathlib import Path
folder = Path("project")
for pattern in ["*.py", "*.txt"]:
    for file in folder.rglob(pattern):
        print(file)

# 42. Path with Input
# User se path input lekar Path object create kar sakte hain.
from pathlib import Path
user_path = input("Enter file path: ")
path = Path(user_path)
print("Path:", path)
print("Exists:", path.exists())


# 43. File Validation
# User-provided path ko validate karna.
from pathlib import Path
user_path = input("Enter file path: ")
path = Path(user_path)
if not path.exists():
    print("Path does not exist.")
elif not path.is_file():
    print("Given path is not a file.")
else:
    print("Valid file:", path)


# 44. Directory Validation
from pathlib import Path
user_path = input("Enter directory path: ")
path = Path(user_path)
if not path.exists():
    print("Directory does not exist.")
elif not path.is_dir():
    print("Given path is not a directory.")
else:
    print("Valid directory:", path)


# 45. File Extension Check
from pathlib import Path
file_path = Path("report.pdf")
if file_path.suffix == ".pdf":
    print("PDF file")


# 46. File Name Check
from pathlib import Path
file_path = Path("data.csv")
if file_path.name == "data.csv":
    print("Correct file.")


# 47. Change File Extension
# .with_suffix() file extension change karne ke liye use hota hai.
from pathlib import Path
file_path = Path("data.txt")
new_path = file_path.with_suffix(".csv")
print(new_path)     # Output: data.csv


# 48. Change File Name
# .with_name() file ka name change karta hai.
from pathlib import Path
file_path = Path("data.txt")
new_path = file_path.with_name("report.txt")
print(new_path)     # Output: report.txt


# 49. Path Parts Access Karna
from pathlib import Path
path = Path("project/data/report.csv")
print("Name:", path.name)
print("Stem:", path.stem)
print("Suffix:", path.suffix)
print("Parent:", path.parent)


# 50. Absolute Path Check
# .is_absolute() check karta hai ki path absolute hai ya nahi.
from pathlib import Path
path = Path("data.txt")
print(path.is_absolute())


# 51. Path Object to String
# str() ka use Path object ko string me convert karne ke liye hota hai.
from pathlib import Path
path = Path("data/data.txt")
path_string = str(path)
print(path_string)
print(type(path_string))


# 52. String to Path
# Path() ka use string ko Path object me convert karne ke liye hota hai.
from pathlib import Path
path_string = "data/data.txt"
path = Path(path_string)
print(path)
print(type(path))


# 53. Path Comparison
from pathlib import Path
path1 = Path("data.txt")
path2 = Path("data.txt")
print(path1 == path2)   # Output: True


# 54. Check Multiple Files
from pathlib import Path
files = [
    Path("data.txt"),
    Path("report.txt"),
    Path("notes.txt")
]
for file in files:
    if file.exists():
        print(file, "exists.")
    else:
        print(file, "does not exist.")


# 55. Exception Handling with pathlib
# pathlib operations ke time exceptions aa sakti hain.
# Example:
# → FileNotFoundError
# → PermissionError
# → FileExistsError
# → IsADirectoryError
# → NotADirectoryError

from pathlib import Path
file_path = Path("missing.txt")
try:
    data = file_path.read_text(encoding="utf-8")
    print(data)
except FileNotFoundError:
    print("File does not exist.")
except PermissionError:
    print("Permission denied.")


# 56. File Read with Exception Handling
from pathlib import Path
file_path = Path("data.txt")
try:
    data = file_path.read_text(encoding="utf-8")
except FileNotFoundError:
    print("File not found.")
else:
    print("File read successfully.")
    print(data)


# 57. Safe File Creation
# exist_ok=True ka use karke directory already exist hone par
# FileExistsError avoid kar sakte hain.
from pathlib import Path
folder = Path("data")
folder.mkdir(exist_ok=True)
print("Directory is ready.")


# 58. Parent Directory Automatically Create Karna
from pathlib import Path
file_path = Path("project/data/files/data.txt")
file_path.parent.mkdir(
    parents=True,
    exist_ok=True
)
file_path.write_text(
    "Hello Python",
    encoding="utf-8"
)
print("File created successfully.")


# 59. Read Multiple Files
from pathlib import Path
folder = Path("documents")
for file in folder.glob("*.txt"):
    try:
        data = file.read_text(encoding="utf-8")
        print("File:", file)
        print(data)
    except Exception as e:
        print("Error:", e)


# 60. Count Files in Directory
from pathlib import Path
folder = Path("documents")
count = 0
for item in folder.iterdir():
    if item.is_file():
        count += 1
print("Total files:", count)


# 61. Count Python Files
from pathlib import Path
folder = Path("project")
count = 0
for file in folder.rglob("*.py"):
    count += 1
print("Total Python files:", count)


# 62. Find Largest File
from pathlib import Path
folder = Path("documents")
largest_file = None
largest_size = 0
for file in folder.rglob("*"):
    if file.is_file():
        size = file.stat().st_size
        if size > largest_size:
            largest_size = size
            largest_file = file

print("Largest file:", largest_file)
print("Size:", largest_size, "bytes")


# 63. Find Files by Extension
from pathlib import Path
folder = Path("documents")
extension = ".txt"
for file in folder.rglob("*"):
    if file.is_file() and file.suffix == extension:
        print(file)


# 64. Real-World Example
# Project ke andar Python files find karna.
from pathlib import Path
project_path = Path("project")
if project_path.exists() and project_path.is_dir():
    python_files = list(
        project_path.rglob("*.py")
    )
    print("Python files:")
    for file in python_files:
        print(file)
else:
    print("Project directory does not exist.")


# 65. Real-World Example
# User se file path lena aur file ka basic information display karna.
from pathlib import Path
user_path = input("Enter file path: ")
file_path = Path(user_path)
if not file_path.exists():
    print("File does not exist.")
elif not file_path.is_file():
    print("Given path is not a file.")
else:
    print("File Name:", file_path.name)
    print("File Stem:", file_path.stem)
    print("Extension:", file_path.suffix)
    print("Parent:", file_path.parent)
    print("Absolute Path:", file_path.resolve())
    print("Size:", file_path.stat().st_size, "bytes")


# 66. Real-World Example
# Text file create, write aur read karna.
from pathlib import Path
file_path = Path("notes.txt")
file_path.write_text(
    "Python pathlib is useful.",
    encoding="utf-8"
)
data = file_path.read_text(
    encoding="utf-8"
)
print(data)


# 67. Real-World Example
# Folder create karke uske andar file create karna.
from pathlib import Path
folder = Path("project/data")
folder.mkdir(
    parents=True,
    exist_ok=True
)
file_path = folder / "info.txt"
file_path.write_text(
    "This file is inside data folder.",
    encoding="utf-8"
)
print("File created:", file_path)


# 68. pathlib vs os.path
# Traditional approach:
import os
os.path.exists("data.txt")
os.path.join("data", "file.txt")

# pathlib approach:
from pathlib import Path
path = Path("data.txt")
path.exists()
path = Path("data") / "file.txt"
# pathlib ka syntax generally more readable aur object-oriented hota hai.


# 69. Common pathlib Methods / Properties

# Path.cwd()    → Current working directory
# Path.home()   → User home directory
# .exists()     → Path exists or not
# .is_file()    → Check file
# .is_dir()     → Check directory
# .mkdir()      → Create directory
# .rmdir()      → Remove empty directory
# .touch()      → Create file
# .unlink()     → Delete file
# .rename()     → Rename file/directory
# .replace()    → Replace file/destination
# .read_text()  → Read text file
# .write_text() → Write text file
# .open()       → Open file
# .iterdir()    → Iterate directory contents
# .glob()       → Search using pattern
# .rglob()      → Recursive pattern search
# .stat()       → File/directory information
# .resolve()    → Absolute/normalized path
# .name         → File/directory name
# .stem         → Name without extension
# .suffix       → File extension
# .parent       → Parent directory
# .parts        → Path components

# 70. Important Path Properties

path = Path("project/data/report.csv")
# path.name     → report.csv
# path.stem     → report
# path.suffix   → .csv
# path.parent   → project/data
# path.parts    → ('project', 'data', 'report.csv')

# 71. Important Points
#
# 1. pathlib Python ka built-in module hai.
# 2. Path pathlib ka main class hai.
# 3. Path object files aur directories ko represent karta hai.
# 4. Path.cwd() current working directory return karta hai.
# 5. Path.home() user ki home directory return karta hai.
# 6. .exists() path existence check karta hai.
# 7. .is_file() file check karta hai.
# 8. .is_dir() directory check karta hai.
# 9. '/' operator paths join karne ke liye use ho sakta hai.
# 10. .name last component ka naam return karta hai.
# 11. .stem extension ke bina file name return karta hai.
# 12. .suffix file extension return karta hai.
# 13. .parent parent directory return karta hai.
# 14. .touch() file create karta hai.
# 15. .mkdir() directory create karta hai.
# 16. .read_text() text file read karta hai.
# 17. .write_text() text file write karta hai.
# 18. .unlink() file delete karta hai.
# 19. .rmdir() empty directory delete karta hai.
# 20. .rename() file/directory rename karta hai.
# 21. .iterdir() directory ke contents iterate karta hai.
# 22. .glob() pattern-based search karta hai.
# 23. .rglob() recursive search karta hai.
# 24. .stat() file metadata provide karta hai.
# 25. Path object ko str() se string me convert kar sakte hain.
# 26. pathlib platform-independent path handling ko easy banata hai.
# 27. File operations ke saath exception handling useful hai.
# 28. mkdir(parents=True) parent directories bhi create kar sakta hai.
# 29. mkdir(exist_ok=True) existing directory par error avoid kar sakta hai.
# 30. pathlib modern Python applications me path handling ke liye useful hai.


# 72. Quick Syntax Revision

from pathlib import Path
path = Path("data.txt")
Path.cwd()
Path.home()
path.exists()
path.is_file()
path.is_dir()
path.name
path.stem
path.suffix
path.parent
path.parts
path.touch()
path.mkdir()
path.read_text()
path.write_text("Hello")
path.unlink()
path.rmdir()
path.rename("new.txt")
path.iterdir()
path.glob("*.txt")
path.rglob("*.py")
path.stat()
path.resolve()


# 73. pathlib Basic Flow
#
# Import Path
#      ↓
# Create Path Object
#      ↓
# Check exists()
#      ↓
# ┌───────────────┐
# │ File          │ → is_file()
# │ Directory     │ → is_dir()
# └───────────────┘
#      ↓
# Perform Operation
#      ↓
# Read / Write / Create / Rename / Delete
#      ↓
# Handle Exceptions if Required


# 74. Final Summary

# pathlib:
# → Python me files aur directories ke paths ko handle karne ka modern
#   aur convenient way hai.

# Main class:
# → Path

# Main operations:
# → Create Path
# → Check Path
# → Read File
# → Write File
# → Create Directory
# → Delete File/Directory
# → Rename
# → Search
# → Get File Information

# Remember:
# Path("data.txt")  → Path object
# path.exists()     → Path exist karta hai ya nahi
# path.is_file()    → File hai ya nahi
# path.is_dir()     → Directory hai ya nahi
# path.name         → File/directory name
# path.stem         → Name without extension
# path.suffix       → Extension
# path.parent       → Parent directory
# path.read_text()  → Read text
# path.write_text() → Write text
# path.glob()       → Search files
# path.rglob()      → Recursive search
# path.unlink()     → Delete file
# path.mkdir()      → Create directory

# Interview Line:
# "pathlib is a Python standard library module that provides
# object-oriented and platform-independent tools for working with
# filesystem paths, files, and directories."