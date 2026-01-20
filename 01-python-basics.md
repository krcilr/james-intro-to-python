# Python Basics

Now that you can run Python programs, let's learn the building blocks of coding!

## Variables: Giving Names to Things

In Scratch, you create variables to store information. Python works the same way, but the syntax is simpler.

**Scratch:**
```
┌──────────────────────────┐
│ set [score v] to (0)     │
└──────────────────────────┘
```

**Python:**
```python
score = 0
```

That's it! You just type the name, an equals sign, and the value.

### Try It: Create Some Variables

Create a new file called `variables.py` and type this:

```python
name = "James"
age = 12
favorite_game = "Minecraft"

print(name)
print(age)
print(favorite_game)
```

Run it! You should see:
```
James
12
Minecraft
```

### Rules for Variable Names

| Rule | Good Example | Bad Example |
|------|--------------|-------------|
| Start with a letter or underscore | `score`, `_secret` | `1st_place` |
| No spaces (use underscores) | `high_score` | `high score` |
| Only letters, numbers, underscores | `player_1` | `player-1` |
| Case matters! | `Score` and `score` are different | - |

## Data Types: Different Kinds of Information

Python knows about different types of data:

| Type | What It Is | Example |
|------|-----------|---------|
| **String** | Text (words, sentences) | `"Hello"` or `'Hello'` |
| **Integer** | Whole numbers | `42`, `-10`, `0` |
| **Float** | Decimal numbers | `3.14`, `-0.5` |
| **Boolean** | True or False | `True`, `False` |

### 🟢 Try It: Mixing Types

```python
# Strings use quotes
greeting = "Hello there!"

# Integers are whole numbers
lives = 3

# Floats have decimals
price = 19.99

# Booleans are True or False
game_over = False

print(greeting)
print(lives)
print(price)
print(game_over)
```

## Math Operations

Python can do math! Just like a calculator.

```python
a = 10
b = 3

print(a + b)    # Addition: 13
print(a - b)    # Subtraction: 7
print(a * b)    # Multiplication: 30
print(a / b)    # Division: 3.333...
print(a ** b)   # Power (10³): 1000
print(a % b)    # Remainder: 1
```

### 🟢 Try It: Calculator

Create `calculator.py`:

```python
# Change these numbers and experiment!
first_number = 15
second_number = 4

added = first_number + second_number
print("Added:", added)

multiplied = first_number * second_number
print("Multiplied:", multiplied)
```

### 🟡 Stretch: Temperature Converter

Can you convert Fahrenheit to Celsius? The formula is:
- Celsius = (Fahrenheit - 32) × 5 / 9

Try creating `temperature.py` that converts 98.6°F to Celsius.

## Getting Input from the User

In Scratch, you use the "ask" block. In Python, we use `input()`.

**Scratch:**
```
┌─────────────────────────────────┐
│ ask [What's your name?] and wait│
└─────────────────────────────────┘
```

**Python:**
```python
name = input("What's your name? ")
```

### Complete Example: A Greeting Program

Create `greeter.py`:

```python
name = input("What's your name? ")
print("Hello, " + name + "!")
print("Nice to meet you!")
```

Run it and type your name when asked!

### Important: Input is Always a String!

When you use `input()`, Python treats everything as text (a string), even numbers!

```python
# This will NOT work correctly!
age = input("How old are you? ")
next_year = age + 1  # ERROR! Can't add string + number
```

To fix this, convert the input to a number:

```python
# This WILL work!
age = input("How old are you? ")
age = int(age)  # Convert string to integer
next_year = age + 1
print("Next year you'll be", next_year)
```

Or do it in one line:

```python
age = int(input("How old are you? "))
```

## Combining Strings (Concatenation)

You can join strings together using `+`:

```python
first_name = "James"
last_name = "Smith"
full_name = first_name + " " + last_name
print(full_name)  # James Smith
```

Or use **f-strings** (the modern way - the `f` before the quote is important!):

```python
name = "James"
age = 12
print(f"My name is {name} and I am {age} years old.")
```

F-strings are awesome because you can put variables right inside the text using `{curly braces}`!

## 🟢 Try It: About Me Program

Create `about_me.py` that asks for information and displays it:

```python
name = input("What is your name? ")
age = int(input("How old are you? "))
favorite_color = input("What's your favorite color? ")

print()  # Empty line for spacing
print("=== All About You ===")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Favorite Color: {favorite_color}")
print(f"In 10 years, you'll be {age + 10}!")
```

## 🟡 Stretch: Mad Libs

Create a simple Mad Libs game! Ask for:
- A noun (person, place, or thing)
- An adjective (describing word)
- A verb (action word)
- Another noun

Then print a silly sentence using their words!

Example output:
```
Enter a noun: elephant
Enter an adjective: sparkly
Enter a verb: danced
Enter another noun: pizza

The sparkly elephant danced on a pizza!
```

## 🔴 Boss Level: Simple Calculator

Create a program that:
1. Asks for two numbers
2. Asks what operation (+, -, *, /)
3. Shows the result

Example:
```
Enter first number: 10
Enter second number: 5
Enter operation (+, -, *, /): *
10 * 5 = 50
```

Hint: You'll need `int()` or `float()` to convert the inputs, and you might need some `if` statements (sneak peek to the next lesson!).

## Comments: Notes to Yourself

Comments are notes in your code that Python ignores. Use `#` to start a comment:

```python
# This is a comment - Python ignores it
name = "James"  # You can also put comments at the end of a line

# Comments help you remember what your code does!
# They're also helpful for other people reading your code.
```

## Checkpoint

Before moving on, make sure you can:

- [ ] Create variables for strings, integers, and floats
- [ ] Do math with variables
- [ ] Get input from the user with `input()`
- [ ] Convert input to numbers with `int()` or `float()`
- [ ] Combine strings with `+` or f-strings
- [ ] Write comments with `#`

Ready for decisions and loops? Head to `02-decisions-and-loops.md`!
