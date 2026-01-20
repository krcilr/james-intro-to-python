# Challenge: Fix the Bugs!
# Difficulty: 🟡 Stretch
#
# This program has BUGS! Your mission is to find and fix them.
# There are 7 bugs hidden in this code.
#
# The program SHOULD:
# 1. Ask for the user's name
# 2. Ask for two numbers
# 3. Let them pick an operation
# 4. Show the result
#
# Test it, find the errors, and fix them!
# Hint: Read error messages carefully - they tell you what's wrong.

# === BUGGY CODE BELOW - FIX IT! ===

print("=== Calculator ===)

name = input("What is your name? )
print("Hello " + Name + "!")

number1 = input("Enter first number: ")
number2 = input("Enter second number: ")

print("Choose an operation:")
print("1) Add")
print("2) Subtract")
print("3) Multiply")

choice = input("Your choice (1-3): ")

if choice == 1:
    result = number1 + number2
    print(f"Result: {result}")
elif choice == "2"
    result = number1 - number2
    print(f"Result: {result}")
elif choice == "3":
    result = number1 * number2
print(f"Result: {result}")

# === END OF BUGGY CODE ===

# Once you fix all 7 bugs, the program should work perfectly!
# 
# Bugs to look for:
# - Missing quotes or parentheses
# - Variable name spelling
# - Converting types
# - Missing colons
# - Indentation errors
