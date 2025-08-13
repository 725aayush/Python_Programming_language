# sets are Mutable, Unordered Collections
# ========== Creating Sets ==========
set1 = {"apple", "banana", "cherry"}
set2 = set(("apple", "banana"))  # Using set() constructor

# ========== Accessing Sets ==========
# Sets are unordered, so no indexing
# Check membership instead
print("banana" in set1)  # Output: True

# ========== Adding Items ==========
set1.add("orange")
print(set1)  # Output: {"apple", "banana", "cherry", "orange"}

set1.update(["mango", "grape"])
print(set1)  # Output: {"apple", "banana", "cherry", "orange", "mango", "grape"}

# ========== Removing Items ==========
set1.remove("banana")  # Raises error if not found
set1.discard("kiwi")   # No error if not found
popped_item = set1.pop()  # Removes random item
set1.clear()           # Empties the set
# del set1             # Deletes the set completely

# ========== Looping Through Sets ==========
for fruit in set1:
    print(fruit)

# ========== Joining Sets ==========
set3 = {1, 2, 3}
set4 = {3, 4, 5}

union_set = set3.union(set4)        # Or set3 | set4
print(union_set)                    # Output: {1, 2, 3, 4, 5}

intersection = set3.intersection(set4)  # Or set3 & set4
print(intersection)                 # Output: {3}

difference = set3.difference(set4)   # Or set3 - set4
print(difference)                   # Output: {1, 2}

# ========== Set Methods ==========
set5 = {1, 2}
set6 = {1, 2, 3, 4}

print(set5.issubset(set6))      # True
print(set6.issuperset(set5))    # True
print(set5.isdisjoint({5, 6}))  # True (no common elements)