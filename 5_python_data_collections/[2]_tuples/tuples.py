# tuples are unchangeable , ordered collection of data in a variable
# ========== Creating Tuples ==========
tuple1 = ("apple", "banana", "cherry")  # Parentheses are optional
tuple2 = "apple", "banana", "cherry"    # Also valid
tuple3 = tuple(("apple", "banana"))     # Using tuple() constructor

# ========== Accessing Tuples ==========
print(tuple1[1])       # Output: "banana" (positive indexing)
print(tuple1[-1])      # Output: "cherry" (negative indexing)
print(tuple1[1:3])     # Output: ("banana", "cherry") (slicing)

# ========== Updating Tuples ==========
# Tuples are immutable, but you can:
# 1. Convert to list, modify, then convert back
temp_list = list(tuple1)
temp_list[1] = "kiwi"
tuple1 = tuple(temp_list)
print(tuple1)  # Output: ("apple", "kiwi", "cherry")

# 2. Concatenate tuples
tuple4 = tuple1 + ("orange",)
print(tuple4)  # Output: ("apple", "kiwi", "cherry", "orange")

# ========== Unpacking Tuples ==========
(green, yellow, red) = tuple1
print(green)  # Output: "apple"

# ========== Looping Through Tuples ==========
for fruit in tuple1:
    print(fruit)

for i in range(len(tuple1)):
    print(tuple1[i])

# ========== Joining Tuples ==========
combined = tuple1 + tuple3
print(combined)  # Output: ("apple", "kiwi", "cherry", "apple", "banana")

multiplied = tuple1 * 2
print(multiplied)  # Output: ("apple", "kiwi", "cherry", "apple", "kiwi", "cherry")

# ========== Tuple Methods ==========
print(tuple1.count("apple"))  # Count occurrences
print(tuple1.index("kiwi"))   # Find first index