# Set


# Set is a mutable collection of unique elements.
# Set me duplicate values automatically remove ho jati hain aur elements ka fixed order/index nahi hota.


# Python Set Properties

# 1. Mutable          → Set ko change kar sakte hain
# 2. Unordered        → Elements ka fixed order/index nahi hota
# 3. Unindexed        → Index se element access nahi kar sakte
# 4. Unique           → Duplicate elements automatically remove ho jate hain
# 5. Iterable         → for loop use kar sakte hain
# 6. Heterogeneous    → Different data types store kar sakte hain
# 7. Dynamic          → Size automatically grow/shrink ho sakta hai
# 8. No Duplicates    → Same element multiple times store nahi hota
# 9. Hashable Items   → Set ke elements generally hashable hone chahiye
# 10. Fast Membership → in / not in operations generally fast hote hain


# Python Set Methods

# set.add(x)                          → Add one element
# set.update(iterable)                → Add multiple elements
# set.remove(x)                       → Remove element; missing value par KeyError
# set.discard(x)                      → Remove element; missing value par error nahi
# set.pop()                           → Remove and return an arbitrary element
# set.clear()                         → Remove all elements
# set.copy()                          → Create a shallow copy
# set.union(other)                    → Combine unique elements
# set.intersection(other)             → Common elements
# set.difference(other)               → Elements present only in first set
# set.symmetric_difference(other)     → Elements present in either set, but not both
# set.issubset(other)                 → Check whether set is subset
# set.issuperset(other)               → Check whether set is superset
# set.isdisjoint(other)               → Check whether sets have no common elements


# Useful Set Operations

# len(set)                            → Return number of elements
# value in set                        → Check whether value exists
# value not in set                    → Check whether value does not exist
# set1 | set2                         → Union
# set1 & set2                         → Intersection
# set1 - set2                         → Difference
# set1 ^ set2                         → Symmetric Difference


# 1. Creating a Set → Elements inside {}
emptySet = set()
print(emptySet)

numbers = {1, 2, 3, 4}
print(numbers)          # Output: {1, 2, 3, 4}


# 2. add() → Add one element
numbers = {1, 2, 3}
numbers.add(4)
print(numbers)          # Output: {1, 2, 3, 4}


# 3. update() → Add multiple elements
numbers = {1, 2, 3}
numbers.update([4, 5, 6])
print(numbers)          # Output: {1, 2, 3, 4, 5, 6}


# 4. remove() → Remove an element
numbers = {10, 20, 30}
numbers.remove(20)
print(numbers)          # Output: {10, 30}


# 5. discard() → Remove an element without error
numbers = {10, 20, 30}
numbers.discard(50)
print(numbers)          # Output: {10, 20, 30}


# 6. pop() → Remove and return an arbitrary element
numbers = {10, 20, 30}
value = numbers.pop()
print(value)            # Output: Arbitrary element
print(numbers)          # Output: Remaining elements


# 7. clear() → Remove all elements
numbers = {1, 2, 3}
numbers.clear()
print(numbers)          # Output: set()


# 8. copy() → Create a copy of the set
numbers = {1, 2, 3}
new_numbers = numbers.copy()
print(new_numbers)     # Output: {1, 2, 3}


# 9. len() → Return number of elements
numbers = {10, 20, 30, 40}
print(len(numbers))     # Output: 4


# 10. Membership → Check value exists
numbers = {10, 20, 30}
print(20 in numbers)    # Output: True
print(50 in numbers)    # Output: False


# 11. Union → Combine unique elements
set1 = {1, 2, 3}
set2 = {3, 4, 5}
result = set1.union(set2)
print(result)           # Output: {1, 2, 3, 4, 5}


# 12. Union Operator | → Combine unique elements
set1 = {1, 2, 3}
set2 = {3, 4, 5}
result = set1 | set2
print(result)           # Output: {1, 2, 3, 4, 5}


# 13. Intersection → Get common elements
set1 = {1, 2, 3}
set2 = {2, 3, 4}
result = set1.intersection(set2)
print(result)           # Output: {2, 3}


# 14. Intersection Operator & → Get common elements
set1 = {1, 2, 3}
set2 = {2, 3, 4}
result = set1 & set2
print(result)           # Output: {2, 3}


# 15. Difference → Elements only in first set
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5}
result = set1.difference(set2)
print(result)           # Output: {1, 2}


# 16. Difference Operator - → Elements only in first set
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5}
result = set1 - set2
print(result)           # Output: {1, 2}


# 17. Symmetric Difference → Elements in either set, but not both
set1 = {1, 2, 3}
set2 = {3, 4, 5}
result = set1.symmetric_difference(set2)
print(result)           # Output: {1, 2, 4, 5}


# 18. Symmetric Difference Operator ^ → Elements in either set, but not both
set1 = {1, 2, 3}
set2 = {3, 4, 5}
result = set1 ^ set2
print(result)           # Output: {1, 2, 4, 5}


# 19. issubset() → Check whether one set is subset of another
set1 = {1, 2}
set2 = {1, 2, 3, 4}
print(set1.issubset(set2))     # Output: True


# 20. issuperset() → Check whether one set contains another set
set1 = {1, 2, 3, 4}
set2 = {1, 2}
print(set1.issuperset(set2))   # Output: True


# 21. isdisjoint() → Check whether sets have no common elements
set1 = {1, 2}
set2 = {3, 4}
print(set1.isdisjoint(set2))   # Output: True


# 22. Duplicate Removal → Set automatically removes duplicates
numbers = [1, 2, 2, 3, 3, 4]
unique_numbers = set(numbers)
print(unique_numbers)          # Output: {1, 2, 3, 4}


# 23. List Conversion → Convert set into list
numbers = {1, 2, 3}
result = list(numbers)
print(result)                   # Output: [1, 2, 3]


# 24. Set Conversion → Convert list into set
numbers = [1, 2, 3, 3, 4]
result = set(numbers)
print(result)                   # Output: {1, 2, 3, 4}


# 25. Empty Set → Use set(), not {}
numbers = set()
print(type(numbers))            # Output: <class 'set'>

# {} creates an empty dictionary
data = {}
print(type(data))               # Output: <class 'dict'>


# 26. Immutable Elements → List cannot be an element of a set
# numbers = {[1, 2], 3}         # TypeError: unhashable type: 'list'


# 27. Tuple as Set Element → Hashable tuple can be an element
numbers = {(1, 2), (3, 4)}
print(numbers)                  # Output: {(1, 2), (3, 4)}


# Important Set Points

# 1. Set is mutable, but its individual elements must generally be hashable.

# 2. Set does NOT support indexing or slicing:
#    numbers = {10, 20, 30}
#    numbers[0]                  # TypeError

# 3. Set automatically removes duplicate values:
#    {1, 2, 2, 3} → {1, 2, 3}

# 4. Empty set banane ke liye set() use karo:
#    {} → Empty Dictionary
#    set() → Empty Set

# 5. remove() and discard() me difference:
#    remove(x)   → x missing ho to KeyError
#    discard(x)  → x missing ho to koi error nahi

# 6. pop() set se arbitrary element remove karta hai.
#    Isliye pop() ko index-based removal ke liye use nahi kar sakte.

# 7. Set is unordered, so output order ko rely nahi karna chahiye.

# 8. Set is very useful for:
#    - Duplicate values remove karna
#    - Fast membership checking
#    - Union / Intersection / Difference operations

# 9. Set ke elements ke liye list/dict jaise mutable objects directly use nahi kar sakte:
#    {[1, 2]}                  # TypeError

# 10. Set itself mutable hai, isliye set ko dictionary key nahi bana sakte.
#     Agar immutable set chahiye to frozenset use hota hai:
#     frozen = frozenset([1, 2, 3])
