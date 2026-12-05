# String 


# String Definition
# String is an immutable collection of ordered characters.
# Characters ko index ke through access kar sakte hain aur string me 
# duplicates allowed hote hain.String ko single quotes (' '), 
# double quotes (" ") ya triple quotes (''' ''') me likhte hain.


# Python String Properties

# 1. Immutable       → Directly change nahi kar sakte
# 2. Indexed         → Index 0 se start hota hai
# 3. Ordered         → Characters ka order maintain hota hai
# 4. Sequence        → Characters ki sequence hoti hai
# 5. Slicing         → text[0:3]
# 6. Negative Index  → text[-1]
# 7. Iterable        → for loop use kar sakte hain
# 8. Duplicates      → Same character multiple times ho sakta hai


# Python String Methods

# str.upper()       → Convert string into uppercase
# str.lower()       → Convert string into lowercase
# str.capitalize()  → Convert first character into uppercase
# str.title()       → Convert first character of every word into uppercase
# str.swapcase()    → Convert uppercase to lowercase and lowercase to uppercase
# str.strip(chars)  → Remove spaces/characters from both sides of string
# str.lstrip(chars) → Remove spaces/characters from left side of string
# str.rstrip(chars) → Remove spaces/characters from right side of string
# str.replace(old,new,count)     → Replace old value with new value in string
# str.split(separator,maxsplit)  → Split string into a list
# str.rsplit(separator,maxsplit) → Split string from right side into a list
# separator.join(iterable)  → Join elements of an iterable into a string
# str.find(sub,start,end)   → Find first occurrence of substring
# str.rfind(sub,start,end)  → Find last occurrence of substring
# str.index(sub,start,end)  → Find index of first occurrence of substring
# str.rindex(sub,start,end) → Find index of last occurrence of substring
# str.count(sub,start,end)  → Count occurrences of substring
# str.startswith(prefix,start,end) → Check whether string starts with given value
# str.endswith(suffix,start,end)   → Check whether string ends with given value
# str.isalpha()   → Check whether all characters are alphabets
# str.isdigit()   → Check whether all characters are digits
# str.isdecimal() → Check whether all characters are decimal characters
# str.isnumeric() → Check whether all characters are numeric
# str.isalnum()   → Check whether all characters are alphabets or numbers
# str.isspace()   → Check whether all characters are whitespace
# str.islower()   → Check whether all cased characters are lowercase
# str.isupper()   → Check whether all cased characters are uppercase
# str.istitle()   → Check whether string is in title case
# str.isidentifier() → Check whether string is a valid Python identifier
# str.isprintable()  → Check whether all characters are printable
# str.center(width,fillchar)  → Center-align string
# str.ljust(width,fillchar)   → Left-align string
# str.rjust(width,fillchar)   → Right-align string
# str.zfill(width)            → Add zeros to the left side of string
# str.encode(encoding,errors) → Encode string into bytes

# len(str)    → Return length of string
# max(str)    → Return maximum character/value from string
# min(str)    → Return minimum character/value from string
# str[::-1]   → Reverse the string
# ord(char)   → Convert character into its Unicode number
# chr(number) → Convert Unicode number into its character

print(ord("A")) # 65
print(ord("B")) # 66
print(chr(66))  # B
print(chr(97))  # a



# String (Deep Dive with Examples for Every Property & Method)


# ============================================================
# Python String Properties (with Examples)
# ============================================================

# 1. Immutable → Directly change nahi kar sakte

text = "Hello"
# text[0] = "J"   
# # Ye ERROR dega: TypeError: 'str' object does not support item assignment

new_text = "J" + text[1:]   # Naya string banana padta hai
print(new_text)   # Output: Jello


# 2. Indexed → Index 0 se start hota hai

text = "Python"
print(text[0])   # Output: P
print(text[3])   # Output: h


# 3. Ordered → Characters ka order maintain hota hai

text = "abc"
print(text)   # Output: abc (order hamesha same rahega - abc, kabhi cba nahi hoga khud se)


# 4. Sequence → Characters ki sequence hoti hai

text = "Data"
print(list(text))   # Output: ['D', 'a', 't', 'a'] (sequence me convert kar sakte hain)


# 5. Slicing → text[0:3]

text = "Programming"
print(text[0:3])    # Output: Pro
print(text[3:6])    # Output: gra
print(text[:4])     # Output: Prog (start chhoda to 0 se maana)
print(text[4:])     # Output: ramming (end chhoda to last tak)
print(text[::2])    # Output: Pormig (step 2 - har doosra character)


# 6. Negative Index → text[-1]

text = "Python"
print(text[-1])    # Output: n (last character)
print(text[-2])    # Output: o (second last)
print(text[-3:])   # Output: hon (last 3 characters)


# 7. Iterable → for loop use kar sakte hain

text = "Hi"
for char in text:
    print(char)
# Output:
# H
# i


# 8. Duplicates → Same character multiple times ho sakta hai

text = "banana"
print(text.count("a"))   # Output: 3 (a teen baar aaya hai, duplicates allowed hain)


# ============================================================
# Python String Methods (with Examples)
# ============================================================

# str.upper() → Convert string into uppercase
text = "hello world"
print(text.upper())   # Output: HELLO WORLD


# str.lower() → Convert string into lowercase
text = "HELLO WORLD"
print(text.lower())   # Output: hello world


# str.capitalize() → Convert first character into uppercase
text = "python programming"
print(text.capitalize())   # Output: Python programming


# str.title() → Convert first character of every word into uppercase
text = "python programming language"
print(text.title())   # Output: Python Programming Language


# str.swapcase() → Convert uppercase to lowercase and lowercase to uppercase
text = "Hello World"
print(text.swapcase())   # Output: hELLO wORLD


# str.strip(chars) → Remove spaces/characters from both sides of string
text = "   Hello World   "
print(text.strip())        # Output: Hello World
text2 = "xxHelloxx"
print(text2.strip("x"))    # Output: Hello


# str.lstrip(chars) → Remove spaces/characters from left side of string
text = "   Hello World   "
print(text.lstrip())       # Output: "Hello World   " (right side ki spaces waisi hi rahengi)
text2 = "xxHello"
print(text2.lstrip("x"))   # Output: Hello


# str.rstrip(chars) → Remove spaces/characters from right side of string
text = "   Hello World   "
print(text.rstrip())       # Output: "   Hello World" (left side ki spaces waisi hi rahengi)
text2 = "Helloxx"
print(text2.rstrip("x"))   # Output: Hello


# str.replace(old,new,count) → Replace old value with new value in string
text = "I like apples, apples are sweet"
print(text.replace("apples", "mangoes"))    # Output: I like mangoes, mangoes are sweet
print(text.replace("apples", "mangoes", 1)) # Output: I like mangoes, apples are sweet (sirf 1 baar)


# str.split(separator,maxsplit) → Split string into a list
text = "apple,banana,orange"
print(text.split(","))          # Output: ['apple', 'banana', 'orange']
print(text.split(",", 1))       # Output: ['apple', 'banana,orange'] (sirf 1 baar split)

text2 = "Hello World Python"
print(text2.split())            # Output: ['Hello', 'World', 'Python'] (default: space se split)

# str.rsplit(separator,maxsplit) → Split string from right side into a list
text = "apple,banana,orange"
print(text.rsplit(",", 1))      # Output: ['apple,banana', 'orange'] (right side se sirf 1 baar split)


# separator.join(iterable) → Join elements of an iterable into a string
words = ["Python", "is", "fun"]
print(" ".join(words))     # Output: Python is fun
print("-".join(words))     # Output: Python-is-fun
print(",".join("abc"))     # Output: a,b,c (string bhi iterable hai)


# str.find(sub,start,end) → Find first occurrence of substring
text = "Hello World, Hello Python"
print(text.find("Hello"))         # Output: 0 (pehla occurrence)
print(text.find("Hello", 5))      # Output: 13 (index 5 ke baad se search)
print(text.find("XYZ"))           # Output: -1 (nahi mila to -1)

# str.rfind(sub,start,end) → Find last occurrence of substring
text = "Hello World, Hello Python"
print(text.rfind("Hello"))        # Output: 13 (last occurrence)
print(text.rfind("XYZ"))          # Output: -1


# str.index(sub,start,end) → Find index of first occurrence of substring
text = "Hello World"
print(text.index("World"))  # Output: 6
print(text.index("XYZ"))    # ERROR dega: ValueError (find() ki tarah -1 nahi deta)

# str.rindex(sub,start,end) → Find index of last occurrence of substring
text = "Hello World, Hello Python"
print(text.rindex("Hello"))       # Output: 13
# print(text.rindex("XYZ"))       # Ye bhi ERROR dega: ValueError


# str.count(sub,start,end) → Count occurrences of substring
text = "banana"
print(text.count("a"))            # Output: 3
print(text.count("an"))           # Output: 2
print(text.count("a", 2))         # Output: 2 (index 2 ke baad se count)


# str.startswith(prefix,start,end) → Check whether string starts with given value
text = "Hello World"
print(text.startswith("Hello"))       # Output: True
print(text.startswith("World"))       # Output: False
print(text.startswith("World", 6))    # Output: True (index 6 se check kiya)


# str.endswith(suffix,start,end) → Check whether string ends with given value
text = "Hello World"
print(text.endswith("World"))         # Output: True
print(text.endswith("Hello"))         # Output: False


# str.isalpha() → Check whether all characters are alphabets
print("Hello".isalpha())     # Output: True
print("Hello123".isalpha())  # Output: False
print("Hello World".isalpha())  # Output: False (space bhi allowed nahi)


# str.isdigit() → Check whether all characters are digits
print("12345".isdigit())     # Output: True
print("123.45".isdigit())    # Output: False (decimal point allowed nahi)
print("12a45".isdigit())     # Output: False


# str.isdecimal() → Check whether all characters are decimal characters
print("12345".isdecimal())   # Output: True
print("12345".isnumeric())   # Output: True
print("²³".isdecimal())      # Output: False (superscript numbers decimal nahi hote)


# str.isnumeric() → Check whether all characters are numeric
print("12345".isnumeric())   # Output: True
print("²³".isnumeric())      # Output: True (isnumeric decimal se zyada broad hai - fractions, superscripts bhi cover karta hai)


# str.isalnum() → Check whether all characters are alphabets or numbers
print("Hello123".isalnum())     # Output: True
print("Hello 123".isalnum())    # Output: False (space allowed nahi)
print("Hello@123".isalnum())    # Output: False (special char allowed nahi)


# str.isspace() → Check whether all characters are whitespace
print("   ".isspace())      # Output: True
print("  a ".isspace())     # Output: False


# str.islower() → Check whether all cased characters are lowercase
print("hello".islower())    # Output: True
print("Hello".islower())    # Output: False
print("hello123".islower()) # Output: True (numbers ignore ho jate hain, sirf letters check hote hain)


# str.isupper() → Check whether all cased characters are uppercase
print("HELLO".isupper())    # Output: True
print("Hello".isupper())    # Output: False


# str.istitle() → Check whether string is in title case
print("Hello World".istitle())   # Output: True
print("Hello world".istitle())   # Output: False (world lowercase hai)


# str.isidentifier() → Check whether string is a valid Python identifier
print("variable_name".isidentifier())   # Output: True
print("123variable".isidentifier())     # Output: False (number se start nahi ho sakta)
print("my-variable".isidentifier())     # Output: False (hyphen allowed nahi)


# str.isprintable() → Check whether all characters are printable
print("Hello World".isprintable())      # Output: True
print("Hello\nWorld".isprintable())     # Output: False (\n newline printable nahi mana jata)


# str.center(width,fillchar) → Center-align string
text = "Hi"
print(text.center(10))         # Output: "    Hi    " (10 width, default space se fill)
print(text.center(10, "*"))    # Output: "****Hi****"


# str.ljust(width,fillchar) → Left-align string
text = "Hi"
print(text.ljust(10, "-"))     # Output: "Hi--------"


# str.rjust(width,fillchar) → Right-align string
text = "Hi"
print(text.rjust(10, "-"))     # Output: "--------Hi"


# str.zfill(width) → Add zeros to the left side of string
text = "42"
print(text.zfill(5))       # Output: 00042
text2 = "-42"
print(text2.zfill(5))      # Output: -0042 (negative sign smartly handle hota hai)


# str.encode(encoding,errors) → Encode string into bytes
text = "Hello"
print(text.encode())               # Output: b'Hello'
print(text.encode("utf-8"))        # Output: b'Hello'


# ============================================================
# Other Important String-related Functions
# ============================================================

# len(str) → Return length of string
text = "Python"
print(len(text))   # Output: 6


# max(str) → Return maximum character/value from string
text = "python"
print(max(text))   # Output: y (alphabetically sabse "bada" character - unicode ke hisaab se)


# min(str) → Return minimum character/value from string
text = "python"
print(min(text))   # Output: h (alphabetically sabse "chhota" character)


# str[::-1] → Reverse the string
text = "Python"
print(text[::-1])   # Output: nohtyP


# ord(char) → Convert character into its Unicode number
print(ord("A"))   # Output: 65
print(ord("B"))   # Output: 66
print(ord("a"))   # Output: 97


# chr(number) → Convert Unicode number into its character
print(chr(66))    # Output: B
print(chr(97))    # Output: a


# ============================================================
# Real-World / DSA Example: Check if a string is a PALINDROME
# ============================================================

def is_palindrome(text):
    text = text.lower().replace(" ", "")
    return text == text[::-1]

print(is_palindrome("Madam"))          # Output: True
print(is_palindrome("Nitin"))          # Output: True
print(is_palindrome("Hello World"))    # Output: False
print(is_palindrome("A man a plan a canal Panama"))   # Output: True


# ============================================================
# Real-World Example: Count vowels in a string
# ============================================================

def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

print(count_vowels("Hello World"))   # Output: 3


# ============================================================
# Real-World Example: Check for Anagram
# ============================================================

def is_anagram(str1, str2):
    return sorted(str1.lower()) == sorted(str2.lower())

print(is_anagram("listen", "silent"))   # Output: True
print(is_anagram("hello", "world"))     # Output: False


# ============================================================
# Quick Revision - Properties
# ============================================================

# Immutable   -> Change nahi kar sakte, naya string banana padta hai
# Indexed     -> 0 se index start hota hai
# Ordered     -> Character order fix rehta hai
# Sequence    -> Characters ki sequence hoti hai (list me convert ho sakti hai)
# Slicing     -> str[start:end:step]
# Negative Index -> str[-1] = last character
# Iterable    -> for loop chal sakta hai
# Duplicates  -> Same character multiple baar aa sakta hai


# ============================================================
# Quick Revision - Most Used Methods
# ============================================================

# Case Conversion  -> upper(), lower(), capitalize(), title(), swapcase()
# Trimming         -> strip(), lstrip(), rstrip()
# Search           -> find(), rfind(), index(), rindex(), count()
# Check Type       -> isalpha(), isdigit(), isalnum(), isspace(), islower(), isupper()
# Split/Join       -> split(), rsplit(), join()
# Alignment        -> center(), ljust(), rjust(), zfill()
# Conversion       -> encode(), ord(), chr()
# Reverse          -> str[::-1]


# ============================================================
# Easy Memory Trick
# ============================================================

# upper/lower/title      -> "CASE CHANGE"
# strip/lstrip/rstrip    -> "TRIM EXTRA STUFF"
# find/index             -> "find() SAFE (-1), index() RISKY (Error)"
# split/join             -> "BREAK APART / STICK TOGETHER"
# isalpha/isdigit/isalnum -> "TYPE CHECK QUESTIONS"
# center/ljust/rjust     -> "ALIGNMENT / PADDING"
# ord/chr                -> "CHARACTER <-> NUMBER (Unicode)"


# ============================================================
# Quick याद रखने वाला chart 🧠
# String/Text ko check karne ke tarike 🔥
# ============================================================

# "in"          → text present hai?       → True / False
# find()        → text kahan hai?         → index / -1
# index()       → text kahan hai?         → index / Error
# startswith()  → starting mein hai?      → True / False
# endswith()    → ending mein hai?        → True / False
# count()       → kitni baar hai?         → count