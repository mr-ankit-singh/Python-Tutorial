# Dictionary


# Dictionary is a mutable collection of key-value pairs.
# Har key unique hoti hai aur us key ke through corresponding value access kar sakte hain.


# Python Dictionary Properties

# 1. Mutable          → Dictionary ko change kar sakte hain
# 2. Key-Value Pair   → Data key:value format me store hota hai
# 3. Unique Keys      → Keys unique hoti hain
# 4. Ordered          → Python 3.7+ me insertion order maintain hota hai
# 5. Indexed by Key   → Value ko key ke through access karte hain
# 6. Iterable         → for loop use kar sakte hain
# 7. Heterogeneous    → Different data types store kar sakte hain
# 8. Dynamic          → Size automatically grow/shrink ho sakta hai
# 9. Fast Lookup      → Key ke through lookup generally fast hota hai
# 10. Hashable Keys   → Keys generally hashable honi chahiye


# Python Dictionary Methods

# dict.get(key,default)          → Get value safely
# dict.keys()                    → Return all keys
# dict.values()                  → Return all values
# dict.items()                   → Return key-value pairs
# dict.update(other)             → Add/update key-value pairs
# dict.pop(key)                  → Remove and return value
# dict.popitem()                 → Remove and return last inserted pair
# dict.clear()                   → Remove all elements
# dict.copy()                    → Create a shallow copy
# dict.setdefault(key,default)   → Get value; add key if missing
# dict.fromkeys(iterable,value)  → Create dictionary from keys


# Useful Dictionary Operations

# len(dict)                      → Return number of key-value pairs
# dict[key]                      → Access value using key
# key in dict                    → Check whether key exists
# key not in dict                → Check whether key does not exist
# dict1 | dict2                  → Merge dictionaries (Python 3.9+)


# 1. Creating a Dictionary
emptyDict = {}
print(emptyDict)

student = {
    "name": "Ankit",
    "age": 25,
    "role": "Developer"
}
print(student)
# Output: {'name': 'Ankit', 'age': 25, 'role': 'Developer'}


# 2. Access Value Using Key
student = {
    "name": "Ankit",
    "age": 25
}

print(student["name"])       # Output: Ankit
print(student["age"])        # Output: 25


# 3. get() → Safely access a value
student = {
    "name": "Ankit",
    "age": 25
}

print(student.get("name"))           # Output: Ankit
print(student.get("city"))           # Output: None
print(student.get("city", "Delhi"))  # Output: Delhi


# 4. Add New Key-Value Pair
student = {
    "name": "Ankit"
}

student["age"] = 25
print(student)
# Output: {'name': 'Ankit', 'age': 25}


# 5. Update Existing Value
student = {
    "name": "Ankit",
    "age": 25
}

student["age"] = 26
print(student)
# Output: {'name': 'Ankit', 'age': 26}


# 6. update() → Add or update multiple key-value pairs
student = {
    "name": "Ankit"
}

student.update({
    "age": 25,
    "role": "Developer"
})

print(student)
# Output: {'name': 'Ankit', 'age': 25, 'role': 'Developer'}


# 7. keys() → Return all keys
student = {
    "name": "Ankit",
    "age": 25,
    "role": "Developer"
}

print(student.keys())
# Output: dict_keys(['name', 'age', 'role'])


# 8. values() → Return all values
student = {
    "name": "Ankit",
    "age": 25,
    "role": "Developer"
}

print(student.values())
# Output: dict_values(['Ankit', 25, 'Developer'])


# 9. items() → Return key-value pairs
student = {
    "name": "Ankit",
    "age": 25
}

print(student.items())
# Output: dict_items([('name', 'Ankit'), ('age', 25)])


# 10. len() → Return number of key-value pairs
student = {
    "name": "Ankit",
    "age": 25,
    "role": "Developer"
}

print(len(student))       # Output: 3


# 11. Membership → Check key exists
student = {
    "name": "Ankit",
    "age": 25
}

print("name" in student)      # Output: True
print("city" in student)      # Output: False


# 12. pop() → Remove and return value
student = {
    "name": "Ankit",
    "age": 25
}
value = student.pop("age")
print(value)                 # Output: 25
print(student)               # Output: {'name': 'Ankit'}


# 13. popitem() → Remove and return last inserted pair
student = {
    "name": "Ankit",
    "age": 25
}
value = student.popitem()
print(value)                 # Output: ('age', 25)
print(student)               # Output: {'name': 'Ankit'}


# 14. clear() → Remove all elements
student = {
    "name": "Ankit",
    "age": 25
}
student.clear()
print(student)               # Output: {}


# 15. copy() → Create a shallow copy
student = {
    "name": "Ankit",
    "age": 25
}
new_student = student.copy()
print(new_student)
# Output: {'name': 'Ankit', 'age': 25}


# 16. setdefault() → Get value or add key if missing
student = {
    "name": "Ankit"
}

print(student.setdefault("name", "Unknown"))
# Output: Ankit

print(student.setdefault("city", "Delhi"))
# Output: Delhi

print(student)
# Output: {'name': 'Ankit', 'city': 'Delhi'}


# 17. Nested Dictionary → Dictionary inside dictionary
students = {
    "student1": {
        "name": "Ankit",
        "age": 25
    },
    "student2": {
        "name": "Rahul",
        "age": 24
    }
}

print(students["student1"]["name"])
# Output: Ankit


# 18. Loop Through Dictionary Keys
student = {
    "name": "Ankit",
    "age": 25
}

for key in student:
    print(key)

# Output:
# name
# age


# 19. Loop Through Dictionary Values
student = {
    "name": "Ankit",
    "age": 25
}

for value in student.values():
    print(value)

# Output:
# Ankit
# 25


# 20. Loop Through Key-Value Pairs
student = {
    "name": "Ankit",
    "age": 25
}

for key, value in student.items():
    print(key, value)

# Output:
# name Ankit
# age 25


# 21. Dictionary Comprehension
numbers = [1, 2, 3, 4]

squares = {number: number ** 2 for number in numbers}

print(squares)
# Output: {1: 1, 2: 4, 3: 9, 4: 16}


# 22. Dictionary fromkeys()
keys = ["name", "age", "role"]

student = dict.fromkeys(keys)

print(student)
# Output: {'name': None, 'age': None, 'role': None}


# 23. fromkeys() with Default Value
keys = ["name", "age", "role"]

student = dict.fromkeys(keys, "Unknown")

print(student)
# Output: {'name': 'Unknown', 'age': 'Unknown', 'role': 'Unknown'}


# 24. Dictionary Merge Using | (Python 3.9+)
dict1 = {"name": "Ankit"}
dict2 = {"age": 25}

result = dict1 | dict2

print(result)
# Output: {'name': 'Ankit', 'age': 25}


# 25. Dictionary Update Using |= (Python 3.9+)
dict1 = {"name": "Ankit"}
dict2 = {"age": 25}

dict1 |= dict2

print(dict1)
# Output: {'name': 'Ankit', 'age': 25}


# Important Dictionary Points

# 1. Dictionary stores data in key:value pairs:
#    {"name": "Ankit", "age": 25}

# 2. Keys must be unique.
#    If same key is repeated, the latest value replaces the previous value:
student = {"name": "Ankit", "name": "Rahul"}
print(student)
# Output: {'name': 'Rahul'}

# 3. Dictionary keys must generally be hashable:
#    String, int, float, tuple etc. can be keys.
#    List, set and dictionary cannot be keys.

# 4. Dictionary values can be of any data type:
student = {
    "name": "Ankit",
    "skills": ["Python", "React"],
    "address": {"city": "Delhi"}
}

# 5. dict[key] vs get(key):
#    dict[key] → Missing key par KeyError
#    dict.get(key) → Missing key par None return karta hai

# 6. "in" operator dictionary me keys check karta hai, values nahi:
student = {"name": "Ankit"}

print("name" in student)       # True
print("Ankit" in student)      # False

# 7. Dictionary insertion order Python 3.7+ me officially guaranteed hai.

# 8. Dictionary mutable hai:
student = {"name": "Ankit"}
student["name"] = "Rahul"
print(student)                 # {'name': 'Rahul'}

# 9. Dictionary indexing nahi karta:
#    student[0]                # KeyError
#    Dictionary ko key ke through access karte hain.

# 10. Empty Dictionary:
student = {}
print(type(student))           # Output: <class 'dict'>

# 11. Dictionary ka real-world use:
#    - JSON-like data
#    - API responses
#    - Configuration
#    - Fast key-based lookup
#    - Counting / frequency
#    - Mapping one value to another

# 12. Dictionary vs List:
#    List       → Index based
#    Dictionary → Key based

# 13. Dictionary vs Set:
#    Dictionary → Key-Value pairs
#    Set        → Only unique values

# 14. Shallow Copy:
#    copy() outer dictionary ka copy banata hai.
#    Nested mutable objects ke liye deep copy alag concept hai.
