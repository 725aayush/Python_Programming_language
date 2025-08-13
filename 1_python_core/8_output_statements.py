# ===== 1. Basic print() =====
print("Hello, World!")  # Simple string output

# ===== 2. Printing Multiple Lines =====
print("Line 1")  
print("Line 2")  

# Using triple quotes for multi-line strings
print("""This is
a multi-line
string output""")

# Using escape sequences (\n for newline)
print("First line\nSecond line")

# ===== 3. Printing Variables =====
name = "Alice"
age = 25

# Method 1: Concatenation (not recommended for complex cases)
print("Name: " + name + ", Age: " + str(age))

# Method 2: Using %-formatting (old-style)
print("Name: %s, Age: %d" % (name, age))

# Method 3: Using str.format()
print("Name: {}, Age: {}".format(name, age))

# Method 4: Using f-strings (Python 3.6+, recommended)
print(f"Name: {name}, Age: {age}")

# ===== 4. Printing with Separators =====
# print() adds a space between arguments by default
print("Python", "is", "awesome")  # Output: Python is awesome

# Changing separator using `sep`
print("Python", "is", "awesome", sep="-")  # Output: Python-is-awesome

# Removing separator (empty string)
print("Python", "is", "awesome", sep="")  # Output: Pythonisawesome

# ===== 5. Changing Line Endings (end=) =====
print("Hello", end=" ")  # Replaces default \n with space
print("World!")  # Output: Hello World!

print("Loading", end="...")  # Output: Loading... (no newline)

# ===== 6. Printing Lists, Tuples, Dictionaries =====
fruits = ["Apple", "Banana", "Cherry"]
print("Fruits:", fruits)  # Output: Fruits: ['Apple', 'Banana', 'Cherry']

person = {"name": "Bob", "age": 30}
print("Person:", person)  # Output: Person: {'name': 'Bob', 'age': 30}

# ===== 7. Redirecting Output to a File =====
#with open("output.txt", "w") as f:
#    print("This will be written to a file", file=f)

#print("Output saved to 'output.txt'")

# ===== 8. Printing with Colors (ANSI Escape Codes) =====
print("\033[91mError: File not found!\033[0m")  # Red text
print("\033[92mSuccess: Operation completed!\033[0m")  # Green text