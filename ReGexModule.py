# Python re Module (Regular Expressions)

# re is a built-in Python module.
# It is used for pattern matching in strings.
# Matlab: "aisa pattern batao, Python text me se wahi dhundh ke dega".
# Mainly used in validation (email, phone, password), text extraction,
# search & replace, string splitting aur parsing problems (DSA / interview).
#
# Regular Expression (Regex) kya hai?
# Regex ek chhoti si "language" hai jisme hum text ka pattern likhte hain.
# Example: \d{3}-\d{4}  ka matlab -> 3 digits, phir "-", phir 4 digits  (e.g. 555-1234)
#
# Note: Simple kaam (jaise startswith, replace, split) ke liye str methods use karo,
# wo zyada fast aur readable hote hain. Regex tab use karo jab pattern complex ho.


# Important Functions in re Module
'''
  1. re.match()      -> String ke SHURU me pattern match karta hai
  2. re.search()     -> Poori string me PEHLA match dhundta hai
  3. re.fullmatch()  -> POORI string pattern se match honi chahiye
  4. re.findall()    -> Saare matches ki LIST deta hai
  5. re.finditer()   -> Saare matches ka ITERATOR (Match objects) deta hai
  6. re.sub()        -> Match ko replace karta hai
  7. re.subn()       -> Replace karta hai aur kitni baar hua wo bhi batata hai
  8. re.split()      -> Pattern pe string ko todta hai
  9. re.compile()    -> Pattern ko pehle se compile karta hai (reuse ke liye)
 10. re.escape()     -> Special characters ko normal text bana deta hai
'''


# ============================================================
# 0. Raw Strings (r"...") - Sabse Pehle Yeh Samjho
# ============================================================

# Regex me backslash (\) bahut use hota hai (\d, \w, \s, \b ...).
# Normal string me Python khud backslash ko escape sequence samajhta hai
# (jaise "\n" = new line, "\b" = backspace).
# Isliye regex pattern hamesha RAW string me likho: r"\d+"
# Raw string me backslash ko jaisa hai waisa hi rakha jata hai.

import re

print("\n")            # Output: (ek khaali line) -> \n new line ban gaya
print(r"\n")           # Output: \n               -> raw string me jaisa likha waisa

print(re.findall(r"\d+", "abc 123 def"))      # Output: ['123']   (SAHI tarika)
# re.findall("\d+", ...) bhi chal jata hai par warning aati hai, "\b" jaise cases me galat result aata hai.
# Rule: Regex pattern = hamesha r"..."


# ============================================================
# 1. re.match() - String ke SHURU me match
# ============================================================

# re.match(pattern, string)
# Sirf string ke starting se match check karta hai.
# Match mila  -> Match object return karta hai
# Match nahi  -> None return karta hai

import re

print(re.match(r"\d+", "123abc"))
# Output: <re.Match object; span=(0, 3), match='123'>

print(re.match(r"\d+", "abc123"))
# Output: None   (shuru me digit nahi hai, beech me hai to bhi match nahi)

# Match object ko seedha if me use kar sakte ho
# Match object = True jaisa, None = False jaisa
if re.match(r"Hello", "Hello World"):
    print("Starts with Hello")        # Output: Starts with Hello


# ============================================================
# 2. re.search() - Poori string me PEHLA match
# ============================================================

# re.search(pattern, string)
# Poori string me left se right dhundta hai aur PEHLA match return karta hai.
# Beech me ho, end me ho, kahin bhi ho, mil jayega.

import re

text = "Python 3.12 released in 2023"

print(re.search(r"\d+", text))
# Output: <re.Match object; span=(7, 8), match='3'>   (sirf pehla match)

print(re.search(r"xyz", text))
# Output: None

# Walrus operator ke saath common idiom (Python 3.8+)
if m := re.search(r"\d{4}", text):
    print("Year:", m.group())          # Output: Year: 2023


# ============================================================
# 3. re.fullmatch() - POORI string match
# ============================================================

# re.fullmatch(pattern, string)
# Poori string pattern se match honi chahiye (shuru se end tak).
# Validation ke liye sabse safe function (^ aur $ likhne ki zarurat nahi).

import re

print(re.fullmatch(r"\d{3}", "123"))
# Output: <re.Match object; span=(0, 3), match='123'>

print(re.fullmatch(r"\d{3}", "1234"))
# Output: None      (4 digits hain, poori string 3 digit wali nahi hai)

print(re.fullmatch(r"\d{3}", "a123"))
# Output: None


# ============================================================
# match vs search vs fullmatch
# ============================================================

import re

s = "abc123"

print(bool(re.match(r"\d+", s)))        # Output: False  (shuru me digit nahi)
print(bool(re.search(r"\d+", s)))       # Output: True   (kahin bhi mil gaya)
print(bool(re.fullmatch(r"\d+", s)))    # Output: False  (poori string digit nahi)
print(bool(re.fullmatch(r"[a-z]+\d+", s)))   # Output: True


# ============================================================
# 4. Match Object ke Methods
# ============================================================

# group()    -> Poora matched text
# group(n)   -> n-th group ka text (group(0) = poora match)
# groups()   -> Saare groups ka tuple
# start()    -> Match kahan se shuru hua (index)
# end()      -> Match kahan khatam hua (index, end shamil nahi)
# span()     -> (start, end) tuple
# groupdict()-> Named groups ka dictionary

import re

m = re.search(r"(\d+)-(\d+)", "tel 022-5551234 ok")

print(m.group())      # Output: 022-5551234   (poora match)
print(m.group(0))     # Output: 022-5551234   (group(0) bhi poora match)
print(m.group(1))     # Output: 022           (pehla bracket)
print(m.group(2))     # Output: 5551234       (doosra bracket)
print(m.groups())     # Output: ('022', '5551234')
print(m.start())      # Output: 4
print(m.end())        # Output: 15
print(m.span())       # Output: (4, 15)

# Python me string[start:end] ki tarah end shamil nahi hota
print("tel 022-5551234 ok"[m.start():m.end()])   # Output: 022-5551234


# ============================================================
# 5. re.findall() - Saare Matches ki List
# ============================================================

# re.findall(pattern, string)
# Saare non-overlapping matches ki LIST (strings) return karta hai.
# Match nahi mila to khaali list [] deta hai.

import re

text = "Python 3.12 released in 2023"
print(re.findall(r"\d+", text))              # Output: ['3', '12', '2023']
print(re.findall(r"[A-Z]\w*", "Hello World Python"))   # Output: ['Hello', 'World', 'Python']
print(re.findall(r"xyz", text))              # Output: []

# IMPORTANT: Groups ho to findall ka output badal jata hai
# 0 group  -> poore match ki list
# 1 group  -> sirf us group ke text ki list
# 2+ group -> tuples ki list

print(re.findall(r"\d\d", "12 34 56"))            # Output: ['12', '34', '56']   (0 group)
print(re.findall(r"(\d)\d", "12 34 56"))          # Output: ['1', '3', '5']      (1 group, sirf group ka text)
print(re.findall(r"(\d)(\d)", "12 34 56"))        # Output: [('1', '2'), ('3', '4'), ('5', '6')]

# Poora match chahiye aur bracket bhi lagana hai? Non-capturing group (?:...) use karo
print(re.findall(r"(?:\d)\d", "12 34 56"))        # Output: ['12', '34', '56']


# ============================================================
# 6. re.finditer() - Match Objects ka Iterator
# ============================================================

# findall sirf text deta hai, finditer poora Match object deta hai
# (start, end, group sab milta hai). Bade data me memory bhi bachata hai.

import re

for m in re.finditer(r"\d+", "a1 b22 c333"):
    print(m.group(), m.start(), m.end())

# Output:
# 1 1 2
# 22 4 6
# 333 8 11


# ============================================================
# 7. re.sub() - Search and Replace
# ============================================================

# re.sub(pattern, replacement, string, count=0, flags=0)
# Pattern jahan jahan mile use replacement se badal deta hai.
# count = 0 matlab saare replace honge, count=2 matlab sirf pehle 2.

import re

print(re.sub(r"\d", "#", "a1b22c333"))               # Output: a#b##c###
print(re.sub(r"\d", "#", "a1b22c333", count=2))      # Output: a#b#2c333
print(re.sub(r"\s+", " ", "too    many     spaces"))# Output: too many spaces

# Backreference: \1, \2 se matched groups ko replacement me use karo
print(re.sub(r"(\w+) (\w+)", r"\2 \1", "hello world"))   # Output: world hello

# Replacement ki jagah FUNCTION de sakte ho (har match pe function chalega)
def double(m):
    return str(int(m.group()) * 2)

print(re.sub(r"\d+", double, "a1 b22 c3"))                # Output: a2 b44 c6
print(re.sub(r"\d+", lambda m: str(int(m.group()) * 2), "a1 b22 c3"))   # Output: a2 b44 c6

# subn() -> (new string, kitni baar replace hua)
print(re.subn(r"\d", "#", "a1b22c333"))                   # Output: ('a#b##c###', 6)


# ============================================================
# 8. re.split() - Pattern pe Split
# ============================================================

# str.split() sirf ek fixed separator pe todta hai.
# re.split() multiple separators / pattern pe tod sakta hai.

import re

print(re.split(r"[,;\s]+", "a, b;c  d"))         # Output: ['a', 'b', 'c', 'd']
print(re.split(r"\d", "a1b2c3d"))                # Output: ['a', 'b', 'c', 'd']
print(re.split(r"\s+", "hello   world  python")) # Output: ['hello', 'world', 'python']

# maxsplit: sirf itni baar todo
print(re.split(r"\d", "a1b2c3d", maxsplit=2))    # Output: ['a', 'b', 'c3d']

# Pattern me bracket (capture group) ho to separator bhi result me aata hai
print(re.split(r"(\d)", "a1b2c"))                # Output: ['a', '1', 'b', '2', 'c']


# ============================================================
# 9. re.compile() - Pattern Pre-compile
# ============================================================

# Ek hi pattern baar baar use ho raha ho to pehle compile kar lo.
# Fayda: Code saaf rehta hai aur loop me speed thodi behtar hoti hai
# (Python re module khud bhi recent patterns cache karta hai).
# Compiled pattern par wahi methods chalte hain: match, search, findall, sub, split ...

import re

pattern = re.compile(r"\d+")

print(pattern.findall("a1 b22 c333"))       # Output: ['1', '22', '333']
print(pattern.search("abc 45"))             # Output: <re.Match object; span=(4, 6), match='45'>
print(pattern.sub("#", "a1 b22"))           # Output: a# b#
print(pattern.pattern)                      # Output: \d+   (original pattern text)

# Flags ke saath compile
word = re.compile(r"python", re.IGNORECASE)
print(word.findall("Python PYTHON python"))  # Output: ['Python', 'PYTHON', 'python']


# ============================================================
# 10. Metacharacters (Special Characters)
# ============================================================

# In characters ka regex me special matlab hota hai:
#
#   .    -> Koi bhi ek character (newline \n ko chhodkar)
#   ^    -> String ki shuruaat
#   $    -> String ka end
#   *    -> 0 ya zyada baar
#   +    -> 1 ya zyada baar
#   ?    -> 0 ya 1 baar (optional)
#   {}   -> Exact count: {3} = 3 baar, {2,4} = 2 se 4 baar, {2,} = 2 ya zyada
#   []   -> Character set: [abc] = a ya b ya c
#   \    -> Special character ko normal banata hai ya special sequence banata hai
#   |    -> OR (a|b = a ya b)
#   ()   -> Group banata hai

import re

# .  (dot)
print(re.findall(r"c.t", "cat cut c9t c\nt"))    # Output: ['cat', 'cut', 'c9t']   (\n match nahi hua)

# ^  aur  $
print(bool(re.search(r"^Hello", "Hello World")))   # Output: True
print(bool(re.search(r"World$", "Hello World")))   # Output: True
print(bool(re.search(r"^World", "Hello World")))   # Output: False

# *  (0 ya zyada)
print(re.findall(r"ab*", "a ab abb abbb"))         # Output: ['a', 'ab', 'abb', 'abbb']

# +  (1 ya zyada)
print(re.findall(r"ab+", "a ab abb abbb"))         # Output: ['ab', 'abb', 'abbb']   (sirf 'a' match nahi)

# ?  (0 ya 1, optional)
print(re.findall(r"colou?r", "color colour"))      # Output: ['color', 'colour']

# {}  (exact count)
print(re.findall(r"\d{3}", "12 123 1234"))         # Output: ['123', '123']   (1234 me se pehle 3 digit)
print(re.findall(r"\d{2,3}", "1 12 123 1234"))     # Output: ['12', '123', '123']
print(re.findall(r"\d{2,}", "1 12 123 1234"))      # Output: ['12', '123', '1234']

# |  (OR)
print(re.findall(r"cat|dog", "cat dog bird"))      # Output: ['cat', 'dog']

# \  (escape): dot ko asli dot ki tarah match karna ho
print(re.findall(r"3\.14", "3.14 and 3x14"))       # Output: ['3.14']
print(re.findall(r"3.14", "3.14 and 3x14"))        # Output: ['3.14', '3x14']   (dot ne x bhi pakad liya)


# ============================================================
# 11. Special Sequences
# ============================================================

#   \d   -> Digit (0-9)
#   \D   -> Digit NAHI
#   \w   -> Word character (a-z, A-Z, 0-9, underscore _)
#   \W   -> Word character NAHI
#   \s   -> Whitespace (space, tab, newline)
#   \S   -> Whitespace NAHI
#   \b   -> Word boundary (word ke start ya end ki jagah)
#   \B   -> Word boundary NAHI
#   \A   -> String ka bilkul start (^ ki tarah, MULTILINE me alag)
#   \Z   -> String ka bilkul end

import re

print(re.findall(r"\d", "a1b2"))              # Output: ['1', '2']
print(re.findall(r"\D", "a1b2"))              # Output: ['a', 'b']
print(re.findall(r"\w+", "hi_there! 99"))     # Output: ['hi_there', '99']
print(re.findall(r"\W", "hi there!"))         # Output: [' ', '!']
print(re.findall(r"\s", "a b\tc"))            # Output: [' ', '\t']
print(re.findall(r"\S+", "a  bc  d"))         # Output: ['a', 'bc', 'd']

# \b (word boundary): poora word match karne ke liye
print(re.findall(r"cat", "cat concat cat."))          # Output: ['cat', 'cat', 'cat']   (concat ke andar bhi mila)
print(re.findall(r"\bcat\b", "cat concat cat."))      # Output: ['cat', 'cat']          (sirf poora word)

# \B (boundary nahi)
print(re.findall(r"\Bcat", "cat concat"))             # Output: ['cat']   (concat ke andar wala)

# Unicode: \w default me unicode letters bhi match karta hai (Hindi, accented)
print(re.findall(r"\w+", "café"))                     # Output: ['café']
print(re.findall(r"\w+", "café", re.ASCII))           # Output: ['caf']    (sirf ASCII)


# ============================================================
# 12. Character Sets [ ]
# ============================================================

#   [abc]    -> a ya b ya c
#   [a-z]    -> a se z tak koi bhi lowercase letter
#   [A-Z]    -> koi bhi uppercase
#   [0-9]    -> \d ke barabar
#   [a-zA-Z0-9] -> alphanumeric
#   [^abc]   -> a, b, c ko CHODKAR koi bhi (^ bracket ke andar = NOT)
#   [.]      -> bracket ke andar special characters normal ho jate hain (. + * etc.)

import re

print(re.findall(r"[aeiou]", "education"))          # Output: ['e', 'u', 'a', 'i', 'o']
print(re.findall(r"[a-c]", "abcdef"))               # Output: ['a', 'b', 'c']
print(re.findall(r"[^aeiou\s]", "go to"))           # Output: ['g', 't']   (vowel aur space nahi)
print(re.findall(r"[.+*]", "1+2*3.4"))              # Output: ['+', '*', '.']   (bracket me escape ki zarurat nahi)
print(re.findall(r"[a-zA-Z]+", "Hello, World 123")) # Output: ['Hello', 'World']

# Hyphen (-) ko normal rakhna ho to end me ya start me likho ya escape karo
print(re.findall(r"[\w-]+", "well-known fact"))      # Output: ['well-known', 'fact']


# ============================================================
# 13. Greedy vs Lazy (Non-Greedy) Matching
# ============================================================

# Quantifiers (*, +, ?, {}) by default GREEDY hote hain:
# yaani jitna zyada ho sake utna match karte hain.
# Unke baad ? laga do to LAZY ho jate hain:
# yaani jitna kam ho sake utna match karte hain.
#
#   Greedy     Lazy
#   *          *?
#   +          +?
#   ?          ??
#   {n,m}      {n,m}?

import re

html = "<b>bold</b> and <i>italic</i>"

print(re.findall(r"<.*>", html))
# Output: ['<b>bold</b> and <i>italic</i>']     (greedy: pehle < se aakhri > tak sab le liya)

print(re.findall(r"<.*?>", html))
# Output: ['<b>', '</b>', '<i>', '</i>']        (lazy: har tag alag alag)

print(re.findall(r"<(.*?)>(.*?)</", html))
# Output: [('b', 'bold'), ('i', 'italic')]

print(re.search(r"a+", "aaaa").group())           # Output: aaaa   (greedy)
print(re.search(r"a+?", "aaaa").group())          # Output: a      (lazy)


# ============================================================
# 14. Groups ( )
# ============================================================

# Group ke 4 kaam hote hain:
#   1. Part ko ek unit banana:       (ab)+     -> ab, abab, ababab
#   2. Text ko alag nikalna:         (\d+)-(\d+) -> groups me alag alag
#   3. OR ko limit karna:            gr(a|e)y  -> gray, grey
#   4. Backreference (dobara use):   (\w)\1    -> repeated character

import re

# 1. Repeat a group
print(re.fullmatch(r"(ab)+", "ababab") is not None)       # Output: True

# 2. Text extract karna
m = re.search(r"(\d{2})/(\d{2})/(\d{4})", "Date: 15/03/2024")
print(m.groups())                                         # Output: ('15', '03', '2024')
day, month, year = m.groups()
print(day, month, year)                                   # Output: 15 03 2024

# 3. OR limit karna
print(re.findall(r"gr(?:a|e)y", "gray grey groy"))        # Output: ['gray', 'grey']

# 4. Backreference \1 (pehle group ka same text dobara)
print(re.findall(r"(\w)\1", "hello aabb"))                # Output: ['l', 'a', 'b']   (double letters)
print(re.search(r"\b(\w+) \1\b", "this is is a test").group())   # Output: is is   (repeated word)


# ============================================================
# 15. Non-Capturing Group (?: ) aur Named Group (?P<name> )
# ============================================================

# (?:...)       -> Group banata hai par result me save nahi karta
# (?P<name>...) -> Group ko naam deta hai (index yaad rakhne ki zarurat nahi)

import re

# Non-capturing
m = re.search(r"(?:Mr|Mrs)\. (\w+)", "Hello Mrs. Sharma")
print(m.groups())                    # Output: ('Sharma',)   (Mrs wala group save nahi hua)

# Named groups
m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})", "Date: 2024-03-15")
print(m.group("year"))               # Output: 2024
print(m.group("month"))              # Output: 03
print(m.groupdict())                 # Output: {'year': '2024', 'month': '03', 'day': '15'}

# sub me named backreference
print(re.sub(r"(?P<y>\d{4})-(?P<m>\d{2})-(?P<d>\d{2})", r"\g<d>/\g<m>/\g<y>", "2024-03-15"))
# Output: 15/03/2024


# ============================================================
# 16. Lookahead aur Lookbehind (Zero-width Assertions)
# ============================================================

# Yeh sirf CHECK karte hain ki aage/peeche kya hai,
# par us text ko match me shamil NAHI karte (zero-width).
#
#   (?=...)    Positive Lookahead   -> aage ... ho
#   (?!...)    Negative Lookahead   -> aage ... NA ho
#   (?<=...)   Positive Lookbehind  -> peeche ... ho
#   (?<!...)   Negative Lookbehind  -> peeche ... NA ho

import re

# Positive lookahead: sirf wo number jiske aage % ho
print(re.findall(r"\d+(?=%)", "50% 20 30%"))          # Output: ['50', '30']

# Negative lookahead: wo number jiske aage % ya digit na ho
print(re.findall(r"\d+(?![\d%])", "50% 20 30%"))      # Output: ['20']

# Positive lookbehind: $ ke baad wale numbers
print(re.findall(r"(?<=\$)\d+", "cost $50 and $20"))  # Output: ['50', '20']

# Negative lookbehind: jiske peeche $ na ho
print(re.findall(r"(?<!\$)\b\d+", "$50 and 30"))      # Output: ['30']

# Lookahead ka use: Password validation (multiple conditions ek saath)
pw = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%!]).{8,}$"
print(bool(re.match(pw, "Abcd@1234")))     # Output: True
print(bool(re.match(pw, "abcd1234")))      # Output: False   (uppercase aur special nahi)

# Lookbehind me fixed-width chahiye (re module me (?<=a+) allowed nahi)


# ============================================================
# 17. Flags (Modifiers)
# ============================================================

#   re.IGNORECASE / re.I  -> Upper/lower case ka fark nahi
#   re.MULTILINE  / re.M  -> ^ aur $ har LINE ke start/end pe lagte hain
#   re.DOTALL     / re.S  -> . newline (\n) ko bhi match kare
#   re.VERBOSE    / re.X  -> Pattern me spaces aur comments likh sakte ho
#   re.ASCII      / re.A  -> \w, \d, \s sirf ASCII ke liye
#   Multiple flags       -> | se jodo: re.I | re.M

import re

# IGNORECASE
print(re.findall(r"python", "Python PYTHON python", re.I))   # Output: ['Python', 'PYTHON', 'python']

# MULTILINE
text = "hi there\nbye now"
print(re.findall(r"^\w+", text))                # Output: ['hi']           (sirf poori string ka start)
print(re.findall(r"^\w+", text, re.M))          # Output: ['hi', 'bye']    (har line ka start)

# DOTALL
print(re.search(r"a.b", "a\nb"))                # Output: None
print(re.search(r"a.b", "a\nb", re.S))          # Output: <re.Match object; span=(0, 3), match='a\nb'>

# VERBOSE: lamba pattern samajhne layak banao
phone = re.compile(r"""
    ^\d{3}      # area code
    -           # separator
    \d{4}$      # number
""", re.X)
print(bool(phone.match("555-1234")))            # Output: True

# Multiple flags
print(re.findall(r"^py\w*", "Python\npyx", re.I | re.M))   # Output: ['Python', 'pyx']

# Inline flag bhi likh sakte ho pattern ke andar
print(re.findall(r"(?i)python", "Python PYTHON"))          # Output: ['Python', 'PYTHON']

# DHYAN: re.sub(pattern, repl, string, re.I) me 4th positional argument "count" hota hai, flags nahi!
# Hamesha flags=re.I likho:
print(re.sub(r"python", "Java", "Python python", flags=re.I))   # Output: Java Java


# ============================================================
# 18. re.escape() - Special Characters ko Normal Banana
# ============================================================

# User se aaye text ko pattern me use karna ho (jisme . * + ? jaise characters ho sakte hain)
# to pehle re.escape() lagao, warna wo special character ban jayenge.

import re

print(re.escape("a.b*c"))                 # Output: a\.b\*c

user_input = "1+1=2"
print(re.findall(re.escape(user_input), "Is 1+1=2 true?"))   # Output: ['1+1=2']
# re.findall(user_input, ...)  bina escape ke galat result deta (+ ka matlab "1 ya zyada")


# ============================================================
# 19. Ready-made Common Patterns
# ============================================================

import re

# 1. Email
email = r"[\w.+-]+@[\w-]+\.[\w.-]+"
for e in ["test@gmail.com", "bad@com", "a.b+c@mail.co.in"]:
    print(e, bool(re.fullmatch(email, e)))
# Output:
# test@gmail.com True
# bad@com False
# a.b+c@mail.co.in True

# 2. Indian Mobile Number (10 digit, 6-9 se start)
mobile = r"[6-9]\d{9}"
for n in ["9876543210", "1234567890", "98765"]:
    print(n, bool(re.fullmatch(mobile, n)))
# Output:
# 9876543210 True
# 1234567890 False
# 98765 False

# 3. Date (YYYY-MM-DD)
print(bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", "2024-03-15")))   # Output: True

# 4. URL (simple)
text = "Visit https://example.com/page?id=5 or http://test.org now"
print(re.findall(r"https?://[\w.-]+(?:/[\w./?%&=-]*)?", text))
# Output: ['https://example.com/page?id=5', 'http://test.org']

# 5. Hashtags aur mentions
print(re.findall(r"#\w+", "Love #Python and #coding"))          # Output: ['#Python', '#coding']
print(re.findall(r"@\w+", "Hi @rahul and @ankit"))              # Output: ['@rahul', '@ankit']

# 6. Hex color code
print(re.findall(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b", "red #ff0000 and #0f0"))
# Output: ['#ff0000', '#0f0']

# 7. IPv4 (leading zero allowed nahi)
octet = r"(?:0|[1-9]\d?|1\d\d|2[0-4]\d|25[0-5])"
ipv4 = rf"{octet}(?:\.{octet}){{3}}"
for ip in ["192.168.1.1", "256.1.1.1", "1.1.1", "192.168.01.1"]:
    print(ip, bool(re.fullmatch(ipv4, ip)))
# Output:
# 192.168.1.1 True
# 256.1.1.1 False
# 1.1.1 False
# 192.168.01.1 False


# ============================================================
# 20. Common Gotchas
# ============================================================

import re

# 1. $ string ke aakhri newline se pehle bhi match kar jata hai
print(bool(re.match(r"^\d+$", "123\n")))         # Output: True   (surprise!)
print(bool(re.fullmatch(r"\d+", "123\n")))       # Output: False  (fullmatch safe hai)

# 2. Invalid pattern -> re.error
try:
    re.compile(r"[a-")
except re.error as e:
    print("Error:", e)       # Output: Error: unterminated character set at position 0

# 3. match() sirf start dekhta hai
print(re.match(r"\d+", "abc123"))                # Output: None

# 4. Match nahi mila to None milta hai, seedha .group() mat lagao
m = re.search(r"\d+", "no digits")
# m.group()                  # AttributeError: 'NoneType' object has no attribute 'group'
print(m.group() if m else "No match")            # Output: No match


# ============================================================
# DSA / INTERVIEW SECTION
# ============================================================

# ------------------------------------------------------------
# 1. Valid Palindrome (alphanumeric only)
# ------------------------------------------------------------
# LeetCode: 125 Valid Palindrome

import re

def is_palindrome(s):
    s = re.sub(r"[^a-z0-9]", "", s.lower())     # sirf letters aur digits rakho
    return s == s[::-1]

print(is_palindrome("A man, a plan, a canal: Panama"))   # Output: True
print(is_palindrome("race a car"))                       # Output: False


# ------------------------------------------------------------
# 2. Word Frequency / Most Common Word
# ------------------------------------------------------------
# LeetCode: 819 Most Common Word

import re
from collections import Counter

text = "Bob hit a ball, the hit BALL flew far after it was hit."
words = re.findall(r"\w+", text.lower())          # punctuation hat gaya
print(Counter(words).most_common(2))              # Output: [('hit', 3), ('ball', 2)]

banned = {"hit"}
count = Counter(w for w in words if w not in banned)
print(count.most_common(1)[0][0])                 # Output: ball


# ------------------------------------------------------------
# 3. Sum of All Numbers in a String
# ------------------------------------------------------------

import re

print(sum(map(int, re.findall(r"-?\d+", "a10b-5c20"))))   # Output: 25


# ------------------------------------------------------------
# 4. Valid Number
# ------------------------------------------------------------
# LeetCode: 65 Valid Number
# Pattern: [sign] ( digits[.digits] ya .digits ) [e/E [sign] digits]

import re

def is_number(s):
    return bool(re.fullmatch(r"[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?", s))

for s in ["2", "-0.1", "4.", "-.9", "2e10", "+6e-1", "abc", "1e", "e3", "99e2.5", "--6", "."]:
    print(repr(s), is_number(s))
# Output:
# '2' True
# '-0.1' True
# '4.' True
# '-.9' True
# '2e10' True
# '+6e-1' True
# 'abc' False
# '1e' False
# 'e3' False
# '99e2.5' False
# '--6' False
# '.' False


# ------------------------------------------------------------
# 5. String to Integer (atoi)
# ------------------------------------------------------------
# LeetCode: 8 String to Integer (atoi)

import re

def my_atoi(s):
    m = re.match(r"\s*([+-]?\d+)", s)       # shuru me spaces, sign, digits
    if not m:
        return 0
    num = int(m.group(1))
    return max(-2**31, min(2**31 - 1, num)) # 32-bit range me clamp

print(my_atoi("   -42"))                    # Output: -42
print(my_atoi("4193 with words"))           # Output: 4193
print(my_atoi("words 987"))                 # Output: 0
print(my_atoi("-91283472332"))              # Output: -2147483648


# ------------------------------------------------------------
# 6. Validate IP Address
# ------------------------------------------------------------
# LeetCode: 468 Validate IP Address (IPv4 part)

import re

octet = r"(?:0|[1-9]\d?|1\d\d|2[0-4]\d|25[0-5])"
ipv4 = re.compile(rf"{octet}(?:\.{octet}){{3}}")

print(bool(ipv4.fullmatch("172.16.254.1")))   # Output: True
print(bool(ipv4.fullmatch("256.256.256.256")))# Output: False
print(bool(ipv4.fullmatch("1.01.1.1")))       # Output: False  (leading zero)


# ------------------------------------------------------------
# 7. camelCase <-> snake_case
# ------------------------------------------------------------

import re

def camel_to_snake(s):
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s).lower()

def snake_to_camel(s):
    return re.sub(r"_([a-z])", lambda m: m.group(1).upper(), s)

print(camel_to_snake("myVariableName"))       # Output: my_variable_name
print(snake_to_camel("my_variable_name"))     # Output: myVariableName


# ------------------------------------------------------------
# 8. Remove Consecutive Duplicates / Run-Length Encoding
# ------------------------------------------------------------
# LeetCode: 443 String Compression (idea), 1209 Remove All Adjacent Duplicates

import re

print(re.sub(r"(.)\1+", r"\1", "aaabbbccd"))                      # Output: abcd

print([m.group() for m in re.finditer(r"(.)\1*", "aaabbc")])      # Output: ['aaa', 'bb', 'c']

# Run-Length Encoding
print(re.sub(r"(.)\1*", lambda m: m.group(1) + str(len(m.group())), "aaabbc"))
# Output: a3b2c1


# ------------------------------------------------------------
# 9. Tokenizer (Basic Calculator ke liye)
# ------------------------------------------------------------
# LeetCode: 224 Basic Calculator, 227 Basic Calculator II
# Expression ko numbers aur operators me todna.

import re

print(re.findall(r"\d+\.?\d*|[+\-*/()]", "12+3*(4-1)"))
# Output: ['12', '+', '3', '*', '(', '4', '-', '1', ')']


# ------------------------------------------------------------
# 10. Overlapping Matches (Lookahead Trick)
# ------------------------------------------------------------
# findall / count non-overlapping matches dete hain.
# Overlapping chahiye to lookahead (?=...) use karo.

import re

print("aaaa".count("aa"))                                       # Output: 2   (non-overlapping)
print([m.start() for m in re.finditer(r"(?=aa)", "aaaa")])      # Output: [0, 1, 2]   (overlapping)
print(len(re.findall(r"(?=aa)", "aaaa")))                       # Output: 3


# ------------------------------------------------------------
# 11. Regular Expression Matching (. aur * ke saath)
# ------------------------------------------------------------
# LeetCode: 10 Regular Expression Matching
# Interview me DP se solve karna hota hai (re module ki allowed nahi hoti).
# Neeche DP solution hai, aur re.fullmatch se compare karke verify kiya hai.
#
#   .  -> koi bhi ek character
#   *  -> pichle character ke 0 ya zyada copies

import re

def is_match(s, p):
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    for j in range(2, n + 1):                    # s khaali ho, tab sirf x* wale pattern match honge
        if p[j - 1] == "*":
            dp[0][j] = dp[0][j - 2]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                # 0 copies: dp[i][j-2]  |  1+ copies: pichla char match kare to dp[i-1][j]
                dp[i][j] = dp[i][j - 2] or (p[j - 2] in (s[i - 1], ".") and dp[i - 1][j])
            else:
                dp[i][j] = p[j - 1] in (s[i - 1], ".") and dp[i - 1][j - 1]
    return dp[m][n]

tests = [("aa", "a"), ("aa", "a*"), ("ab", ".*"), ("aab", "c*a*b"), ("mississippi", "mis*is*p*.")]
for s, p in tests:
    print(s, p, is_match(s, p), bool(re.fullmatch(p, s)))
# Output:
# aa a False False
# aa a* True True
# ab .* True True
# aab c*a*b True True
# mississippi mis*is*p*. False False


# ------------------------------------------------------------
# 12. Count Vowels / Consonants / Digits
# ------------------------------------------------------------

import re

s = "Hello World 2024"
print(len(re.findall(r"[aeiou]", s, re.I)))         # Output: 3   (vowels)
print(len(re.findall(r"[b-df-hj-np-tv-z]", s, re.I)))   # Output: 7   (consonants)
print(len(re.findall(r"\d", s)))                    # Output: 4   (digits)


# ------------------------------------------------------------
# 13. Mask Sensitive Data
# ------------------------------------------------------------

import re

print(re.sub(r"\d(?=\d{4})", "*", "9876543210"))    # Output: ******3210   (last 4 digit chhodkar mask)
print(re.sub(r"(?<=.).(?=[^@]*@)", "*", "rahul@gmail.com"))   # Output: r****@gmail.com


# ------------------------------------------------------------
# 14. Extract Data from Log Lines
# ------------------------------------------------------------

import re

log = "2024-03-15 ERROR [db] Connection failed"
m = re.match(r"(?P<date>[\d-]+) (?P<level>[A-Z]+) \[(?P<module>\w+)\] (?P<msg>.*)", log)
print(m.groupdict())
# Output: {'date': '2024-03-15', 'level': 'ERROR', 'module': 'db', 'msg': 'Connection failed'}


# ============================================================
# Performance aur Best Practices
# ============================================================

# 1. Simple kaam ke liye str methods use karo (fast + readable):
#      "abc".startswith("a")     > re.match(r"a", "abc")
#      "a,b".split(",")          > re.split(",", "a,b")
#      "abc".replace("a", "x")   > re.sub("a", "x", "abc")
#
# 2. Loop me same pattern baar baar use ho to re.compile() karo.
#
# 3. Catastrophic Backtracking se bacho:
#    (a+)+$  jaise nested quantifiers bahut slow ho jate hain.
#    Example: re.match(r"(a+)+$", "a" * 30 + "b")   <- bahut der lagegi (exponential time)
#    Nested + / * likhne se bacho.
#
# 4. Lazy quantifier (.*?) aur specific pattern ([^>]*) greedy .* se aksar safe aur tez hote hain.
#
# 5. Poori string validate karni ho to fullmatch use karo (^ $ ke gotcha se bacho).
#
# 6. Regex se HTML parse mat karo (BeautifulSoup use karo) aur nested brackets ((())) regex se nahi hote.
#
# 7. LeetCode / interview me regex "allowed" hai ya nahi, pehle poochho.
#    Regex Matching, Wildcard Matching jaise problems me DP expected hota hai.


# ============================================================
# Time Complexity Note
# ============================================================

# Simple patterns (no nested quantifiers)  -> O(n) (string length ke hisaab se)
# re.sub / findall / split                 -> O(n) simple patterns pe
# Nested quantifiers (a+)+                 -> Exponential tak ja sakta hai (worst case)
# Regex Matching DP (LeetCode 10)          -> O(m * n) time, O(m * n) space

r'''
# ============================================================
# Quick Comparison
# ============================================================

  re.match(p, s)      -> Sirf START me match            (None ya Match)
  re.search(p, s)     -> Kahin bhi PEHLA match          (None ya Match)
  re.fullmatch(p, s)  -> POORI string match             (None ya Match)
  re.findall(p, s)    -> Saare matches ki LIST (strings)
  re.finditer(p, s)   -> Saare matches ka ITERATOR (Match objects)
  re.sub(p, r, s)     -> Replace
  re.split(p, s)      -> Pattern pe todna
  re.compile(p)       -> Pattern reuse ke liye

  \d  digit            \D  non-digit
  \w  word char        \W  non-word
  \s  whitespace       \S  non-whitespace
  \b  word boundary    \B  non-boundary

  *   0 ya zyada       *?  lazy version
  +   1 ya zyada       +?  lazy version
  ?   0 ya 1           {n,m}  n se m baar

  (...)     capture group
  (?:...)   non-capturing group
  (?P<n>..) named group
  (?=...)   lookahead      (?!...)   negative lookahead
  (?<=...)  lookbehind     (?<!...)  negative lookbehind

# ============================================================
# Most Important re Use-Cases
# ============================================================

                          re
                          |
      +-----------+-------+--------+-------------+
      |           |                |             |
  match/search/  findall/        sub/split      compile
  fullmatch      finditer           |               |
      |           |             Replace/        Reuse pattern
  Validation   Extraction       Clean text      Fast loops
  (email,      (numbers,        (spaces,
   phone,       emails,          camelCase,
   password)    words)           masking)

# ============================================================
# Quick Revision
# ============================================================

  r"..."          -> Pattern hamesha raw string me
  match           -> Start se check
  search          -> Kahin bhi pehla
  fullmatch       -> Poori string (validation ke liye best)
  findall         -> List of strings (group ho to group ka text / tuples)
  finditer        -> Match objects (start, end, group)
  sub             -> Replace (function bhi de sakte ho)
  split           -> Multiple separators pe todo
  compile         -> Baar baar use ho to
  group(n)        -> n-th bracket ka text, group(0) = poora match
  Flags           -> re.I (case), re.M (lines), re.S (dot=newline), re.X (verbose)

# ============================================================
# Interview Golden Rules
# ============================================================

  1. Pattern hamesha raw string r"..." me likho
  2. Validation ke liye re.fullmatch use karo (^ $ ke newline gotcha se bacho)
  3. Match None ho sakta hai -> .group() se pehle check karo
  4. findall me group ho to output badal jata hai -> (?:...) use karo
  5. Greedy .* se bacho jab tag/quote ke beech ka text chahiye -> .*? use karo
  6. Poora word match karna ho -> \bword\b
  7. User ka text pattern me jaye to re.escape() lagao
  8. Overlapping matches chahiye -> lookahead (?=...)
  9. Flags ko sub me flags=re.I likho (positional dene se wo count ban jata hai)
  10. Regex Matching / Wildcard Matching jaise problems DP se solve karo
  11. Nested quantifiers (a+)+ likhne se bacho (catastrophic backtracking)
  12. Simple kaam ke liye str methods (startswith, replace, split) behtar hain

# ============================================================
# Common Mistakes
# ============================================================

  re.findall("\d+", s)        -> Raw string nahi, warning / galat result
  re.match(r"\d+", "abc123")  -> None (match sirf start dekhta hai, search use karo)
  re.search(...).group()      -> AttributeError agar match nahi mila
  re.findall(r"(\d)\d", s)    -> Sirf group ka text milta hai, poora match nahi
  re.sub(p, r, s, re.I)       -> re.I count ban gaya! flags=re.I likho
  re.match(r"^\d+$", "12\n")  -> True aata hai ($ newline se pehle bhi match karta hai)
  r"<.*>"                     -> Greedy, poora text kha jata hai, r"<.*?>" use karo
  re.compile("[a-")           -> re.error (invalid pattern)
  (?<=a+)                     -> Error, lookbehind fixed width hona chahiye
  user text bina re.escape    -> . + * special character bankar galat match

# ============================================================
# Easy Memory Trick
# ============================================================

  match      -> "MATCH = shuru se milao"
  search     -> "SEARCH = poori string me dhundo"
  fullmatch  -> "FULLMATCH = poori string ek jaisi"
  findall    -> "FIND ALL = sab nikalo, list me"
  sub        -> "SUB = SUBSTITUTE, badal do"
  split      -> "SPLIT = pattern pe kaat do"
  .          -> "DOT = koi bhi ek character"
  *  +  ?    -> "STAR = 0+,  PLUS = 1+,  QUESTION = 0 ya 1"
  \d \w \s   -> "DIGIT, WORD, SPACE"
  \b         -> "BOUNDARY = word ki sarhad"
  ?          (quantifier ke baad) -> "LAZY = kam se kam lo"

'''
