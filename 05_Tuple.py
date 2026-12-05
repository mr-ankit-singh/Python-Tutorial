# Tuple


# Tuple is an immutable collection of ordered elements.
# Elements ko index ke through access kar sakte hain, lekin tuple create hone ke baad uske elements change nahi kar sakte.


# Python Tuple Properties

# 1. Immutable        → Directly change nahi kar sakte
# 2. Indexed          → Index 0 se start hota hai
# 3. Ordered          → Elements ka order maintain hota hai
# 4. Sequence         → Elements ki sequence hoti hai
# 5. Slicing          → tuple[0:3]
# 6. Negative Index   → tuple[-1]
# 7. Iterable         → for loop use kar sakte hain
# 8. Duplicates       → Same element multiple times ho sakta hai
# 9. Heterogeneous    → Different data types store kar sakte hain
# 10. Fixed           → Size change nahi kar sakte
# 11. Hashable        → Tuple hashable ho sakta hai agar uske elements hashable hain
# 12. Faster          → Generally list ke comparison me tuple iteration/access efficient hota hai


# Python Tuple Methods

# tuple.count(x)              → Count occurrences of a value
# tuple.index(x,start,end)    → Find index of first occurrence


# Useful Tuple Operations

# len(tuple)                  → Return number of elements
# max(tuple)                  → Return maximum value
# min(tuple)                  → Return minimum value
# sum(tuple)                  → Return sum of numeric elements
# tuple[start:end]            → Return a portion of the tuple
# tuple[::-1]                 → Reverse the tuple
# value in tuple              → Check whether value exists in the tuple
# value not in tuple          → Check whether value does not exist
# tuple1 + tuple2             → Combine two tuples
# tuple * n                   → Repeat a tuple n times


# 1. Creating a Tuple → Elements inside ()
numbers = (1, 2, 3, 4)
print(numbers)      # Output: (1, 2, 3, 4)

name = "Ankit" , "Nandini" , "Dev"
print(name)         # Output: ('Ankit', 'Nandini', 'Dev')
print(type(name))   # Output: <class 'tuple'>

flower = ("rose", )
print(flower)       # Output: ('rose',)
print(type(flower)) # Output: <class 'tuple'>


# 2. count() → Count occurrences
numbers = (1, 2, 2, 3, 2)
print(numbers.count(2))     # Output: 3


# 3. index() → Find index of an element
numbers = (10, 20, 30, 40)
print(numbers.index(30))        # Output: 2
# print(numbers.index(50))      # ValueError


# 4. len() → Return length
numbers = (10, 20, 30, 40)
print(len(numbers))     # Output: 4


# 5. max() → Return maximum value
numbers = (10, 50, 20, 30)
print(max(numbers))     # Output: 50


# 6. min() → Return minimum value
numbers = (10, 50, 20, 30)
print(min(numbers))     # Output: 10


# 7. sum() → Return sum
numbers = (10, 20, 30)
print(sum(numbers))     # Output: 60


# 8. Slicing → Get a portion of the tuple
numbers = (10, 20, 30, 40, 50)
print(numbers[1:4])     # Output: (20, 30, 40)


# 9. Negative Indexing → Access from the end
numbers = (10, 20, 30, 40)
print(numbers[-1])      # Output: 40
print(numbers[-2])      # Output: 30


# 10. Membership → Check value exists
numbers = (10, 20, 30)
print(20 in numbers)    # Output: True
print(50 in numbers)    # Output: False


# 11. Tuple Concatenation → Combine tuples
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
result = tuple1 + tuple2
print(result)   # Output: (1, 2, 3, 4, 5, 6)


# 12. Tuple Repetition → Repeat tuple
numbers = (1, 2)
print(numbers * 3)      # Output: (1, 2, 1, 2, 1, 2)


# 13. Single Element Tuple → Comma is required
number = (10,)
print(type(number))     # Output: <class 'tuple'>

# Without comma, it is not a tuple
number = (10)
print(type(number))     # Output: <class 'int'>


# 14. Tuple Packing → Multiple values automatically form a tuple
numbers = 10, 20, 30
print(numbers)          # Output: (10, 20, 30)


# 15. Tuple Unpacking → Assign tuple values to variables
numbers = (10, 20, 30)
a, b, c = numbers

print(a)                # Output: 10
print(b)                # Output: 20
print(c)                # Output: 30


# 16. Extended Unpacking → * collects multiple values
numbers = (10, 20, 30, 40, 50)
a, *b, c = numbers

print(a)                # Output: 10
print(b)                # Output: [20, 30, 40]
print(c)                # Output: 50


# 17. Immutability → Tuple elements cannot be changed
numbers = (10, 20, 30)
# numbers[0] = 100      # TypeError


# 18. Nested Tuple → Tuple can contain another tuple
numbers = ((1, 2), (3, 4))
print(numbers[0])       # Output: (1, 2)
print(numbers[0][1])    # Output: 2


# 19. Tuple Conversion → Convert list into tuple
numbers = [1, 2, 3]
result = tuple(numbers)
print(result)           # Output: (1, 2, 3)


# 20. List Conversion → Convert tuple into list
numbers = (1, 2, 3)
result = list(numbers)
print(result)           # Output: [1, 2, 3]


# Important Tuple Points

# 1. Tuple is immutable, so append(), remove(), pop(), insert(), clear()
#    and sort() methods are not available.

# 2. Tuple has only two built-in methods:
#    count() and index()

# 3. Single-element tuple ke liye comma mandatory hai:
#    (10,) → Tuple
#    (10)  → Integer

# 4. Tuple can contain mutable objects like list:
numbers = ([1, 2], 3)
numbers[0].append(4)
print(numbers)          # Output: ([1, 2, 4], 3)

# Note: Tuple itself is immutable, but mutable objects inside it can change.

# 5. Tuple is commonly used for fixed data that should not be modified.

# 6. Tuple can be used as a dictionary key only when all its elements are hashable:
point = (10, 20)
data = {point: "Coordinates"}
print(data)             # Output: {(10, 20): 'Coordinates'}

# 7. Tuple Unpacking
# * ka use karke multiple values ko ek variable me collect kar sakte hain
numbers = (10, 20, 30)
a, b, c = numbers
print(a, b, c)    # Output: 10 20 30

numbers = (10, 20, 30)
a, b = numbers    # Output: ValueError

numbers = (10, 20, 30, 40, 50)
a, *b, c = numbers
print(a, b, c)    # Output: 10 [20, 30, 40] 50