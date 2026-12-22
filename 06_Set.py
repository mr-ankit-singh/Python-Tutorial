# Set

# Set is a mutable collection of unique elements.
# Set me duplicate values automatically remove ho jati hain aur
# elements ka fixed order/index nahi hota.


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


# ═══════════════════════════════════════════════════════════════════════════════════
# EXAMPLES → Har block alag program hai.
# Kisi ek block ko select karo → Ctrl + Alt + N (Code Runner)
# ya Shift + Enter → sirf wahi block chalega.
# ═══════════════════════════════════════════════════════════════════════════════════
                                                                                     

# ───────────────────────────────────────────────────────────────────────────────────
# 1. Creating a Set → Elements inside {}
# Program: Ek khaali set aur ek numbers wala set banata hai aur dono print karta hai.
# ───────────────────────────────────────────────────────────────────────────────────
emptySet = set()
print("Empty set   :", emptySet)       # Output: Empty set   : set()

numbers = {1, 2, 3, 4}
print("Numbers set :", numbers)        # Output: Numbers set : {1, 2, 3, 4}


# ───────────────────────────────────────────────────────────────────────────────────
# 2. add() → Add one element
# Program: Set {1, 2, 3} me ek naya element 4 add karta hai.
# ───────────────────────────────────────────────────────────────────────────────────
numbers = {1, 2, 3}
numbers.add(4)
print("After add(4):", numbers)        # Output: After add(4): {1, 2, 3, 4}


# ───────────────────────────────────────────────────────────────────────────────────
# 3. update() → Add multiple elements
# Program: Ek list [4, 5, 6] ke saare elements ek saath set me add karta hai.
# ───────────────────────────────────────────────────────────────────────────────────
numbers = {1, 2, 3}
numbers.update([4, 5, 6])
print("After update:", numbers)        # Output: After update: {1, 2, 3, 4, 5, 6}


# ───────────────────────────────────────────────────────────────────────────────────
# 4. remove() → Remove an element
# Program: Set se value 20 hata deta hai (value na ho to KeyError aata hai).
# ───────────────────────────────────────────────────────────────────────────────────
numbers = {10, 20, 30}
numbers.remove(20)
print("After remove(20):", numbers)    # Output: After remove(20): {10, 30}


# ───────────────────────────────────────────────────────────────────────────────────
# 5. discard() → Remove an element without error
# Program: 50 set me nahi hai, phir bhi discard() error nahi deta,
#          set waisa hi rehta hai.
# ───────────────────────────────────────────────────────────────────────────────────
numbers = {10, 20, 30}
numbers.discard(50)
print("After discard(50):", numbers)   # Output: After discard(50): {10, 20, 30}


# ───────────────────────────────────────────────────────────────────────────────────
# 6. pop() → Remove and return an arbitrary element
# Program: Set se koi bhi ek element nikal ke return karta hai,
#          aur bacha hua set dikhata hai.
# ───────────────────────────────────────────────────────────────────────────────────
numbers = {10, 20, 30}
value = numbers.pop()
print("Popped value :", value)         # Output: koi bhi ek element (fixed nahi)
print("Remaining set:", numbers)       # Output: bache hue 2 elements


# ───────────────────────────────────────────────────────────────────────────────────
# 7. clear() → Remove all elements
# Program: Set ke saare elements hata ke use khaali kar deta hai.
# ───────────────────────────────────────────────────────────────────────────────────
numbers = {1, 2, 3}
numbers.clear()
print("After clear():", numbers)       # Output: After clear(): set()


# ───────────────────────────────────────────────────────────────────────────────────
# 8. copy() → Create a copy of the set
# Program: Set ki copy banata hai; copy me change karne se original nahi badalta.
# ───────────────────────────────────────────────────────────────────────────────────
numbers = {1, 2, 3}
new_numbers = numbers.copy()
new_numbers.add(4)
print("Original:", numbers)            # Output: Original: {1, 2, 3}
print("Copy    :", new_numbers)        # Output: Copy    : {1, 2, 3, 4}


# ───────────────────────────────────────────────────────────────────────────────────
# 9. len() → Return number of elements
# Program: Set me kitne elements hain, wo count karke batata hai.
# ───────────────────────────────────────────────────────────────────────────────────
numbers = {10, 20, 30, 40}
print("Total elements:", len(numbers)) # Output: Total elements: 4


# ───────────────────────────────────────────────────────────────────────────────────
# 10. Membership → Check value exists
# Program: Check karta hai ki 20 aur 50 set me hain ya nahi.
# ───────────────────────────────────────────────────────────────────────────────────
numbers = {10, 20, 30}
print("20 in set?", 20 in numbers)     # Output: 20 in set? True
print("50 in set?", 50 in numbers)     # Output: 50 in set? False


# ───────────────────────────────────────────────────────────────────────────────────
# 11. Union → Combine unique elements
# Program: Dono sets ke saare elements ek set me jodta hai
#          (common 3 sirf ek baar aata hai).
# ───────────────────────────────────────────────────────────────────────────────────
set1 = {1, 2, 3}
set2 = {3, 4, 5}
result = set1.union(set2)
print("Union:", result)                # Output: Union: {1, 2, 3, 4, 5}


# ───────────────────────────────────────────────────────────────────────────────────
# 12. Union Operator | → Combine unique elements
# Program: Wahi union, lekin method ki jagah | operator se.
# ───────────────────────────────────────────────────────────────────────────────────
set1 = {1, 2, 3}
set2 = {3, 4, 5}
result = set1 | set2
print("Union using | :", result)       # Output: Union using | : {1, 2, 3, 4, 5}


# ───────────────────────────────────────────────────────────────────────────────────
# 13. Intersection → Get common elements
# Program: Sirf wo elements nikalta hai jo DONO sets me hain.
# ───────────────────────────────────────────────────────────────────────────────────
set1 = {1, 2, 3}
set2 = {2, 3, 4}
result = set1.intersection(set2)
print("Common elements:", result)      # Output: Common elements: {2, 3}


# ───────────────────────────────────────────────────────────────────────────────────
# 14. Intersection Operator & → Get common elements
# Program: Wahi common elements, lekin & operator se.
# ───────────────────────────────────────────────────────────────────────────────────
set1 = {1, 2, 3}
set2 = {2, 3, 4}
result = set1 & set2
print("Common using & :", result)      # Output: Common using & : {2, 3}


# ───────────────────────────────────────────────────────────────────────────────────
# 15. Difference → Elements only in first set
# Program: Wo elements nikalta hai jo set1 me hain lekin set2 me NAHI hain.
# ───────────────────────────────────────────────────────────────────────────────────
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5}
result = set1.difference(set2)
print("Only in set1:", result)         # Output: Only in set1: {1, 2}


# ───────────────────────────────────────────────────────────────────────────────────
# 16. Difference Operator - → Elements only in first set
# Program: Wahi difference, lekin - operator se.
# ───────────────────────────────────────────────────────────────────────────────────
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5}
result = set1 - set2
print("Only in set1 using - :", result)   # Output: Only in set1 using - : {1, 2}


# ───────────────────────────────────────────────────────────────────────────────────
# 17. Symmetric Difference → Elements in either set, but not both
# Program: Wo elements nikalta hai jo sirf EK set me hain (common 3 hata deta hai).
# ───────────────────────────────────────────────────────────────────────────────────
set1 = {1, 2, 3}
set2 = {3, 4, 5}
result = set1.symmetric_difference(set2)
print("Not common:", result)           # Output: Not common: {1, 2, 4, 5}


# ───────────────────────────────────────────────────────────────────────────────────
# 18. Symmetric Difference Operator ^ → Elements in either set, but not both
# Program: Wahi symmetric difference, lekin ^ operator se.
# ───────────────────────────────────────────────────────────────────────────────────
set1 = {1, 2, 3}
set2 = {3, 4, 5}
result = set1 ^ set2
print("Not common using ^ :", result)  # Output: Not common using ^ : {1, 2, 4, 5}


# ───────────────────────────────────────────────────────────────────────────────────
# 19. issubset() → Check whether one set is subset of another
# Program: Check karta hai ki set1 ke saare elements set2 me hain ya nahi.
# ───────────────────────────────────────────────────────────────────────────────────
set1 = {1, 2}
set2 = {1, 2, 3, 4}
print("set1 subset of set2?", set1.issubset(set2))
# Output: set1 subset of set2? True


# ───────────────────────────────────────────────────────────────────────────────────
# 20. issuperset() → Check whether one set contains another set
# Program: Check karta hai ki set1 ke andar set2 ke saare elements hain ya nahi.
# ───────────────────────────────────────────────────────────────────────────────────
set1 = {1, 2, 3, 4}
set2 = {1, 2}
print("set1 superset of set2?", set1.issuperset(set2))
# Output: set1 superset of set2? True


# ───────────────────────────────────────────────────────────────────────────────────
# 21. isdisjoint() → Check whether sets have no common elements
# Program: Check karta hai ki dono sets me ek bhi common element NAHI hai.
# ───────────────────────────────────────────────────────────────────────────────────
set1 = {1, 2}
set2 = {3, 4}
print("No common element?", set1.isdisjoint(set2))
# Output: No common element? True


# ───────────────────────────────────────────────────────────────────────────────────
# 22. Duplicate Removal → Set automatically removes duplicates
# Program: List me repeat values hain; set() banate hi duplicates hat jaate hain.
# ───────────────────────────────────────────────────────────────────────────────────
numbers = [1, 2, 2, 3, 3, 4]
unique_numbers = set(numbers)
print("Unique values:", unique_numbers)  # Output: Unique values: {1, 2, 3, 4}


# ───────────────────────────────────────────────────────────────────────────────────
# 23. List Conversion → Convert set into list
# Program: Set ko list me badalta hai (ab index se access kar sakte ho).
# ───────────────────────────────────────────────────────────────────────────────────
numbers = {1, 2, 3}
result = list(numbers)
print("As list:", result)              # Output: As list: [1, 2, 3]
print("First item:", result[0])        # Output: First item: 1


# ───────────────────────────────────────────────────────────────────────────────────
# 24. Set Conversion → Convert list into set
# Program: List ko set me badalta hai; repeat wala 3 sirf ek baar bachta hai.
# ───────────────────────────────────────────────────────────────────────────────────
numbers = [1, 2, 3, 3, 4]
result = set(numbers)
print("As set:", result)               # Output: As set: {1, 2, 3, 4}


# ───────────────────────────────────────────────────────────────────────────────────
# 25. Empty Set → Use set(), not {}
# Program: Dikhata hai ki set() khaali SET banata hai, jabki {} khaali DICTIONARY.
# ───────────────────────────────────────────────────────────────────────────────────
numbers = set()
print("set() type:", type(numbers))    # Output: set() type: <class 'set'>

data = {}
print("{} type   :", type(data))       # Output: {} type   : <class 'dict'>


# ───────────────────────────────────────────────────────────────────────────────────
# 26. Immutable Elements → List cannot be an element of a set
# Program: List ko set me daalne ki koshish karta hai →
#          TypeError pakad ke message dikhata hai.
# ───────────────────────────────────────────────────────────────────────────────────
try:
    numbers = {(1, 2), 3}              # tuple chalega
    numbers = {[1, 2], 3}              # list NAHI chalegi
except TypeError as error:
    print("Error:", error)             # Output: Error: ... unhashable type: 'list'
                                       # (message Python version pe depend karta hai)


# ───────────────────────────────────────────────────────────────────────────────────
# 27. Tuple as Set Element → Hashable tuple can be an element
# Program: Tuples (immutable) ko set ke elements ki tarah store karta hai.
# ───────────────────────────────────────────────────────────────────────────────────
numbers = {(1, 2), (3, 4)}
print("Set of tuples:", numbers)       # Output: Set of tuples: {(1, 2), (3, 4)}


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

# 9. Set ke elements ke liye list/dict jaise mutable objects
#    directly use nahi kar sakte:
#    {[1, 2]}                  # TypeError

# 10. Set itself mutable hai, isliye set ko dictionary key nahi bana sakte.
#     Agar immutable set chahiye to frozenset use hota hai:

#    - Union / Intersection / Difference operations


