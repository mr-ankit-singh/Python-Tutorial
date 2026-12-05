# List


# List is a mutable collection of ordered elements.
# Elements ko index ke through access kar sakte hain aur list me duplicates allowed 
# hote hain.


# Python List Properties

# 1. Mutable          → Directly change kar sakte hain
# 2. Indexed          → Index 0 se start hota hai
# 3. Ordered          → Elements ka order maintain hota hai
# 4. Sequence         → Elements ki sequence hoti hai
# 5. Slicing          → list[0:3]
# 6. Negative Index   → list[-1]
# 7. Iterable         → for loop use kar sakte hain
# 8. Duplicates       → Same element multiple times ho sakta hai
# 9. Heterogeneous    → Different data types store kar sakte hain
# 10. Dynamic         → Size automatically grow/shrink ho sakta hai


# Python List Methods

# list.append(val)          → Add element at the end of the list
# list.extend(iterable)     → Add multiple elements at the end
# list.insert(index,val)    → Add element at a specific index
# list.remove(val)          → Remove first occurrence of a value
# list.pop(index)           → Remove and return element from an index
# list.clear()              → Remove all elements from the list
# list.index(val,start,end) → Find index of first occurrence
# list.count(val)           → Count occurrences of a value
# list.sort(key,reverse)    → Sort the list
# list.reverse()            → Reverse the list
# list.copy()               → Create a shallow copy of the list


# Useful List Operations

# len(list)               → Return number of elements
# max(list)               → Return maximum value
# min(list)               → Return minimum value
# sum(list)               → Return sum of numeric elements
# list[start:end]         → Return a portion of the list
# list[::-1]              → Reverse the list
# value in list           → Check whether value exists in the list
# value not in list       → Check whether value does not exist
# list1 + list2           → Combine two lists
# list * n                → Repeat a list n times



# 1. append() → Add element at the end
numbers = [1, 2, 3]
numbers.append(4)
print(numbers)      # Output: [1, 2, 3, 4]


# 2. extend() → Add multiple elements
numbers = [1, 2, 3]
numbers.extend([4, 5, 6])
print(numbers)      # Output: [1, 2, 3, 4, 5, 6]


# 3. insert() → Add element at a specific index
numbers = [1, 2, 4]
numbers.insert(2, 3)
print(numbers)      # Output: [1, 2, 3, 4]


# 4. remove() → Remove first occurrence
numbers = [10, 20, 30, 20]
numbers.remove(20)
print(numbers)      # Output: [10, 30, 20]


# 5. pop() → Remove and return element
numbers = [10, 20, 30]
value = numbers.pop()
print(value)        # Output: 30
print(numbers)      # Output: [10, 20]


# 6. clear() → Remove all elements
numbers = [1, 2, 3]
numbers.clear()
print(numbers)      # Output: []


# 7. index() → Find index of an element
numbers = [10, 20, 30, 40]
print(numbers.index(30))        # Output: 2
print(numbers.index(50))        # Output: ValueError


# 8. count() → Count occurrences
numbers = [1, 2, 2, 3, 2]
print(numbers.count(2))     # Output: 3


# 9. sort() → Sort the list
numbers = [40, 10, 30, 20]
numbers.sort()
print(numbers)      # Output: [10, 20, 30, 40]


# 10. reverse() → Reverse the list
numbers = [1, 2, 3, 4]
numbers.reverse()
print(numbers)      # Output: [4, 3, 2, 1]


# 11. copy() → Create a copy of the list
numbers = [1, 2, 3]
new_numbers = numbers.copy()
print(new_numbers)      # Output: [1, 2, 3]


# 12. len() → Return length
numbers = [10, 20, 30, 40]
print(len(numbers))     # Output: 4


# 13. max() → Return maximum value
numbers = [10, 50, 20, 30]
print(max(numbers))     # Output: 50


# 14. min() → Return minimum value
numbers = [10, 50, 20, 30]
print(min(numbers))     # Output: 10


# 15. sum() → Return sum
numbers = [10, 20, 30]
print(sum(numbers))     # Output: 60


# 16. Slicing → Get a portion of the list
numbers = [10, 20, 30, 40, 50]
print(numbers[1:4])     # Output: [20, 30, 40]


# 17. Negative Indexing → Access from the end
numbers = [10, 20, 30, 40]
print(numbers[-1])  # Output: 40
print(numbers[-2])  # Output: 30


# 18. Membership → Check value exists
numbers = [10, 20, 30]
print(20 in numbers)    # Output : True
print(50 in numbers)    # Output : False


# 19. List Concatenation → Combine lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]
result = list1 + list2
print(result)   # Output: [1, 2, 3, 4, 5, 6]


# 20. List Repetition → Repeat list
numbers = [1, 2]
print(numbers * 3)  # Output: [1, 2, 1, 2, 1, 2]
