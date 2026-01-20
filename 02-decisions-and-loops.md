# Decisions and Loops

Now things get interesting! We're going to teach your programs to make decisions and repeat actions.

## If Statements: Making Decisions

In Scratch, you use "if" blocks to make decisions:

**Scratch:**
```
┌─────────────────────────────────┐
│ if <touching [wall v]?> then    │
│   ┌───────────────────────────┐ │
│   │ say [Ouch!]               │ │
│   └───────────────────────────┘ │
└─────────────────────────────────┘
```

**Python:**
```python
if touching_wall:
    print("Ouch!")
```

### The Structure of an If Statement

```python
if condition:
    # Code here runs if condition is True
    print("This runs if true")
```

**Important:** Notice the `:` after the condition and the **indentation** (4 spaces) before the code inside!

### Comparison Operators

To make conditions, you need to compare things:

| Operator | Meaning | Example |
|----------|---------|---------|
| `==` | Equal to | `score == 100` |
| `!=` | Not equal to | `name != "Bob"` |
| `>` | Greater than | `age > 18` |
| `<` | Less than | `health < 0` |
| `>=` | Greater than or equal | `points >= 50` |
| `<=` | Less than or equal | `lives <= 0` |

**Warning:** `=` and `==` are different!
- `=` means "set this value" (assignment)
- `==` means "check if equal" (comparison)

### 🟢 Try It: Age Checker

Create `age_check.py`:

```python
age = int(input("How old are you? "))

if age >= 13:
    print("You're a teenager!")

if age >= 18:
    print("You're an adult!")

if age < 10:
    print("You're in single digits!")
```

## If-Else: Either This or That

Sometimes you want to do one thing OR another, but not both.

**Scratch:**
```
┌─────────────────────────────────┐
│ if <key [space v] pressed?> then│
│   ┌───────────────────────────┐ │
│   │ jump                      │ │
│   └───────────────────────────┘ │
│ else                            │
│   ┌───────────────────────────┐ │
│   │ fall                      │ │
│   └───────────────────────────┘ │
└─────────────────────────────────┘
```

**Python:**
```python
if space_pressed:
    print("Jump!")
else:
    print("Fall!")
```

### 🟢 Try It: Pass or Fail

```python
score = int(input("Enter your test score: "))

if score >= 60:
    print("You passed! Nice job!")
else:
    print("You didn't pass. Keep practicing!")
```

## If-Elif-Else: Multiple Choices

What if you have more than two options? Use `elif` (short for "else if"):

```python
score = int(input("Enter your score: "))

if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Great job!")
elif score >= 70:
    print("C - Good work!")
elif score >= 60:
    print("D - Passing!")
else:
    print("F - Need more practice")
```

Python checks each condition from top to bottom and runs the first one that's True.

### 🟡 Stretch: Rock Paper Scissors (vs Computer)

Create a simple game where the computer always picks "rock" and you have to guess:

```python
player = input("Enter rock, paper, or scissors: ")
computer = "rock"  # Computer always picks rock for now

print(f"Computer chose: {computer}")

if player == computer:
    print("It's a tie!")
elif player == "paper":
    print("You win! Paper covers rock!")
elif player == "scissors":
    print("You lose! Rock smashes scissors!")
else:
    print("You win! Wait... that's not a valid choice!")
```

## Loops: Doing Things Over and Over

Loops let you repeat code without typing it over and over.

### The While Loop

A `while` loop keeps running as long as its condition is True.

**Scratch:**
```
┌─────────────────────────────────┐
│ repeat until <touching [goal v]>│
│   ┌───────────────────────────┐ │
│   │ move (10) steps           │ │
│   └───────────────────────────┘ │
└─────────────────────────────────┘
```

**Python:**
```python
while not touching_goal:
    move(10)
```

### 🟢 Try It: Countdown

```python
countdown = 5

while countdown > 0:
    print(countdown)
    countdown = countdown - 1

print("Blast off!")
```

**Important:** Make sure your loop will eventually stop! If the condition is always True, you'll have an infinite loop (your program will run forever - press Ctrl+C to stop it).

### The For Loop

A `for` loop runs a specific number of times. Perfect for when you know how many repetitions you need.

**Scratch:**
```
┌─────────────────────────────────┐
│ repeat (10)                     │
│   ┌───────────────────────────┐ │
│   │ move (10) steps           │ │
│   └───────────────────────────┘ │
└─────────────────────────────────┘
```

**Python:**
```python
for i in range(10):
    print("Moving!")
```

### Understanding range()

`range()` creates a sequence of numbers:

```python
for i in range(5):
    print(i)
# Prints: 0, 1, 2, 3, 4
```

Notice it starts at 0 and stops BEFORE 5!

You can also specify start and stop:

```python
for i in range(1, 6):
    print(i)
# Prints: 1, 2, 3, 4, 5
```

### 🟢 Try It: Times Tables

```python
number = int(input("Which times table? "))

for i in range(1, 11):
    result = number * i
    print(f"{number} x {i} = {result}")
```

## Combining Loops and Decisions

The real power comes when you combine these!

### 🟢 Try It: Guessing Game

This is the classic beginner project! Create `guessing_game.py`:

```python
import random

# Pick a random number between 1 and 10
secret_number = random.randint(1, 10)
guesses = 0

print("I'm thinking of a number between 1 and 10...")

while True:
    guess = int(input("Your guess: "))
    guesses = guesses + 1
    
    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print(f"You got it! It took you {guesses} guesses.")
        break  # Exit the loop
```

New things here:
- `import random` - lets us use random number functions
- `random.randint(1, 10)` - picks a random integer from 1 to 10
- `while True` - loop forever (until we break)
- `break` - exit the loop immediately

### 🟡 Stretch: Add Guess Limit

Modify the guessing game so the player only gets 3 guesses. If they don't get it, tell them the answer!

Hints:
- Use a `while guesses < 3` loop instead of `while True`
- After the loop, check if they won or lost

### 🟡 Stretch: FizzBuzz

This is a famous coding challenge! Print numbers 1 to 20, but:
- If divisible by 3, print "Fizz" instead
- If divisible by 5, print "Buzz" instead  
- If divisible by both 3 and 5, print "FizzBuzz" instead

Hint: Use `%` (remainder). If `number % 3 == 0`, the number is divisible by 3.

Expected output:
```
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
16
17
Fizz
19
Buzz
```

## Boolean Logic: and, or, not

You can combine conditions:

```python
age = 15
has_permission = True

# Both must be true
if age >= 13 and has_permission:
    print("You can play!")

# Either can be true
if age < 10 or has_permission:
    print("You get a discount!")

# Flip true to false (or false to true)
if not has_permission:
    print("Access denied!")
```

## 🔴 Boss Level: Number Guessing Game Deluxe

Upgrade the guessing game with all these features:
1. Range from 1 to 100
2. Track the number of guesses
3. Limit to 7 guesses
4. After each guess, tell them if they're "hot" (within 10) or "cold" (more than 20 away)
5. Ask if they want to play again when the game ends

This is a real challenge! Break it down into pieces and tackle one feature at a time.

## Checkpoint

Before moving on, make sure you can:

- [ ] Use `if`, `elif`, and `else` to make decisions
- [ ] Use comparison operators (`==`, `!=`, `>`, `<`, `>=`, `<=`)
- [ ] Create a `while` loop that eventually stops
- [ ] Create a `for` loop with `range()`
- [ ] Combine loops and decisions
- [ ] Use `break` to exit a loop early
- [ ] Use `and`, `or`, `not` to combine conditions

Ready to organize your code better? Head to `03-functions-and-projects.md`!
