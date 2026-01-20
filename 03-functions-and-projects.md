# Functions and Projects

You've learned the basics! Now let's learn how to organize code into reusable pieces and build some real projects.

## Functions: Reusable Code Blocks

In Scratch, you can make "My Blocks" - custom blocks that do specific things. Python has the same idea: **functions**.

**Scratch:**
```
┌─────────────────────────────────┐
│ define [jump]                   │
│   ┌───────────────────────────┐ │
│   │ change y by (50)          │ │
│   │ wait (0.5) seconds        │ │
│   │ change y by (-50)         │ │
│   └───────────────────────────┘ │
└─────────────────────────────────┘
```

**Python:**
```python
def jump():
    print("Jumping up!")
    print("Floating...")
    print("Coming back down!")
```

### Creating a Function

```python
def say_hello():
    print("Hello there!")
    print("Nice to see you!")

# Now USE the function (call it):
say_hello()
say_hello()  # You can call it as many times as you want!
```

**Important parts:**
- `def` - tells Python you're defining a function
- `say_hello` - the name of your function
- `()` - parentheses (we'll put stuff in here later)
- `:` - colon at the end
- Indented code - what the function does

### 🟢 Try It: Your First Function

Create `functions_practice.py`:

```python
def greet():
    print("=" * 20)
    print("   WELCOME!")
    print("=" * 20)

def countdown():
    print("3...")
    print("2...")
    print("1...")
    print("GO!")

# Call the functions
greet()
countdown()
```

## Functions with Parameters

Parameters let you pass information INTO a function.

**Scratch:**
```
┌─────────────────────────────────┐
│ define [greet (name)]           │
│   ┌───────────────────────────┐ │
│   │ say (join [Hello ] (name))│ │
│   └───────────────────────────┘ │
└─────────────────────────────────┘
```

**Python:**
```python
def greet(name):
    print(f"Hello, {name}!")

greet("James")      # Prints: Hello, James!
greet("Dad")        # Prints: Hello, Dad!
greet("Minecraft")  # Prints: Hello, Minecraft!
```

### Multiple Parameters

```python
def introduce(name, age, hobby):
    print(f"This is {name}.")
    print(f"They are {age} years old.")
    print(f"They love {hobby}!")

introduce("James", 12, "coding")
introduce("Alex", 10, "soccer")
```

### 🟢 Try It: Mad Libs Function

```python
def mad_lib(noun, adjective, verb):
    print(f"The {adjective} {noun} decided to {verb}!")

# Try different combinations!
mad_lib("robot", "tiny", "dance")
mad_lib("pizza", "flying", "sing")
mad_lib("dinosaur", "sparkly", "code")
```

## Functions that Return Values

Functions can also send information BACK using `return`.

```python
def add(a, b):
    return a + b

result = add(5, 3)
print(result)  # Prints: 8

# You can use it directly too:
print(add(10, 20))  # Prints: 30
```

### 🟢 Try It: Calculator Functions

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

# Use your calculator!
print("5 + 3 =", add(5, 3))
print("10 - 4 =", subtract(10, 4))
print("6 * 7 =", multiply(6, 7))
print("20 / 4 =", divide(20, 4))
```

### 🟡 Stretch: Temperature Functions

Create functions to convert temperatures:

```python
def fahrenheit_to_celsius(f):
    # Your code here!
    pass  # Remove this and add your code

def celsius_to_fahrenheit(c):
    # Your code here!
    pass

# Test them:
print(fahrenheit_to_celsius(32))   # Should print 0
print(fahrenheit_to_celsius(212))  # Should print 100
print(celsius_to_fahrenheit(0))    # Should print 32
print(celsius_to_fahrenheit(100))  # Should print 212
```

Formulas:
- Celsius = (Fahrenheit - 32) × 5 / 9
- Fahrenheit = Celsius × 9 / 5 + 32

## Breaking Down Problems

The real skill in programming is taking a big problem and breaking it into smaller pieces.

### Example: Rock Paper Scissors

Instead of one big mess of code, break it into functions:

```python
import random

def get_computer_choice():
    """Pick a random choice for the computer."""
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)

def get_player_choice():
    """Ask the player for their choice."""
    choice = input("Enter rock, paper, or scissors: ")
    return choice.lower()  # Make it lowercase

def determine_winner(player, computer):
    """Figure out who won."""
    if player == computer:
        return "tie"
    elif player == "rock" and computer == "scissors":
        return "player"
    elif player == "paper" and computer == "rock":
        return "player"
    elif player == "scissors" and computer == "paper":
        return "player"
    else:
        return "computer"

def display_result(player, computer, winner):
    """Show the result of the game."""
    print(f"\nYou chose: {player}")
    print(f"Computer chose: {computer}")
    
    if winner == "tie":
        print("It's a tie!")
    elif winner == "player":
        print("You WIN!")
    else:
        print("Computer wins!")

# Main game
print("=== Rock Paper Scissors ===")
player = get_player_choice()
computer = get_computer_choice()
winner = determine_winner(player, computer)
display_result(player, computer, winner)
```

Notice how each function does ONE thing. This makes code:
- Easier to read
- Easier to fix
- Easier to change

## Lists: Storing Multiple Things

Lists let you store multiple items in one variable.

```python
# A list of favorite games
games = ["Minecraft", "Fortnite", "Roblox"]

print(games[0])  # First item: Minecraft
print(games[1])  # Second item: Fortnite
print(games[2])  # Third item: Roblox

# Python counts from 0, not 1!
```

### Working with Lists

```python
fruits = ["apple", "banana", "cherry"]

# Add to the end
fruits.append("orange")

# How many items?
print(len(fruits))  # 4

# Loop through all items
for fruit in fruits:
    print(f"I like {fruit}!")
```

### 🟢 Try It: Shopping List

```python
shopping_list = []

print("Shopping List Maker!")
print("Type 'done' when finished.\n")

while True:
    item = input("Add item: ")
    if item == "done":
        break
    shopping_list.append(item)

print("\n=== Your Shopping List ===")
for i, item in enumerate(shopping_list, 1):
    print(f"{i}. {item}")
```

## Mini-Project Ideas

Here are some projects to practice your skills! Start with the easier ones.

### 🟢 Project 1: Quiz Game

Create a quiz with at least 5 questions:

```python
score = 0

answer = input("What is the capital of France? ")
if answer.lower() == "paris":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! It's Paris.")

# Add more questions...

print(f"\nFinal score: {score}/5")
```

**Challenge:** Put questions in a list and use a loop!

### 🟡 Project 2: Adventure Game

Create a text adventure where choices matter:

```python
print("You wake up in a dark forest.")
print("There's a path to the LEFT and one to the RIGHT.")

choice = input("Which way? (left/right): ").lower()

if choice == "left":
    print("\nYou find a friendly dragon who gives you treasure!")
    print("YOU WIN!")
elif choice == "right":
    print("\nYou fall into a pit.")
    print("GAME OVER")
else:
    print("\nYou stand there confused.")
    print("A squirrel judges you.")
```

**Challenge:** Add more choices and paths!

### 🟡 Project 3: Password Generator

Generate random passwords:

```python
import random

def generate_password(length):
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%"
    password = ""
    for i in range(length):
        password = password + random.choice(characters)
    return password

# Generate some passwords
print("=== Password Generator ===")
length = int(input("How long should the password be? "))
print(f"\nYour password: {generate_password(length)}")
```

### 🔴 Project 4: Hangman

Create a word guessing game:

1. Pick a random word from a list
2. Show blanks for each letter (like "_ _ _ _ _")
3. Let player guess letters
4. Track wrong guesses
5. Win if they guess the word, lose after too many wrong guesses

This is a bigger project - try breaking it into functions like:
- `pick_random_word()`
- `display_word(word, guessed_letters)`
- `is_letter_in_word(letter, word)`
- `play_game()`

### 🔴 Project 5: Simple Chatbot

Create a bot that responds to different inputs:

```python
def chatbot_response(message):
    message = message.lower()
    
    if "hello" in message or "hi" in message:
        return "Hello! How are you?"
    elif "how are you" in message:
        return "I'm just a program, but I'm doing great!"
    elif "bye" in message:
        return "Goodbye! Have a great day!"
    elif "joke" in message:
        return "Why do programmers prefer dark mode? Because light attracts bugs!"
    else:
        return "Interesting! Tell me more."

print("Chatbot: Hi! I'm a simple chatbot. Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    if user_input.lower() == "bye":
        print("Chatbot: Goodbye!")
        break
    response = chatbot_response(user_input)
    print(f"Chatbot: {response}")
```

**Challenge:** Add more responses and make it smarter!

## What's Next?

You now know the fundamentals of Python! Here's what you might explore next:

1. **Libraries and Modules** - Use code other people wrote (like `pygame` for games)
2. **File Handling** - Save and load data from files
3. **Classes and Objects** - Organize code even better (like sprites in Scratch!)
4. **Web Development** - Make websites with JavaScript
5. **Game Development** - Build real games with Pygame or Godot

## Checkpoint

Before you consider yourself done with the basics:

- [ ] Create functions with `def`
- [ ] Pass parameters to functions
- [ ] Return values from functions
- [ ] Use lists to store multiple items
- [ ] Loop through lists with `for`
- [ ] Complete at least 2 mini-projects

## Keep Building!

The best way to learn programming is to BUILD THINGS. Don't just read - actually make stuff!

Think of something YOU want to create:
- A game you'd actually play
- Something that solves a real problem for you
- A tool that makes something easier

Then figure out how to build it, piece by piece. That's what real programmers do!

---

*Check out `using-ai-wisely.md` to learn how to use AI as a learning partner, and `when-stuck.md` when you hit roadblocks!*
