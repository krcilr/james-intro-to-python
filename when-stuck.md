# When You're Stuck

Getting stuck is normal. Every programmer gets stuck multiple times a day. What separates good programmers from frustrated ones is knowing how to get unstuck.

## Step 1: Read the Error Message

Error messages look scary, but they're actually trying to help you! Let's learn to read them.

### Anatomy of an Error Message

```
Traceback (most recent call last):
  File "game.py", line 5, in <module>
    print(scroe)
NameError: name 'scroe' is not defined
```

| Part | What It Tells You |
|------|------------------|
| `File "game.py"` | Which file has the problem |
| `line 5` | Which line to look at |
| `print(scroe)` | The actual code with the problem |
| `NameError: name 'scroe' is not defined` | What went wrong |

In this case, Python doesn't know what `scroe` is because we misspelled `score`!

## Common Errors (And What They Mean)

### SyntaxError

**What it means:** You broke Python's grammar rules.

```python
# Common causes:
print("Hello"    # Missing closing parenthesis
if score > 10    # Missing colon
print "Hello"    # Missing parentheses (Python 3)
```

**How to fix:** Check the line mentioned AND the line before it. Look for missing `:`, `)`, `]`, or quotes.

### NameError

**What it means:** You used a name Python doesn't recognize.

```python
print(scroe)  # Misspelled 'score'
print(Score)  # Capital S but variable is 'score'
print(x)      # Never created variable 'x'
```

**How to fix:** Check your spelling! Python is case-sensitive.

### TypeError

**What it means:** You're trying to do something with the wrong type of data.

```python
age = input("How old? ")  # This is a string
next_year = age + 1       # Can't add string + number!

# Fix:
age = int(input("How old? "))
next_year = age + 1
```

**How to fix:** Make sure you're using the right data types. Convert if needed with `int()`, `str()`, `float()`.

### IndentationError

**What it means:** Your spacing is wrong.

```python
if score > 10:
print("You win!")  # Missing indentation!

# Fix:
if score > 10:
    print("You win!")  # 4 spaces of indentation
```

**How to fix:** Use exactly 4 spaces for each indentation level. Don't mix tabs and spaces.

### IndexError

**What it means:** You tried to access something that doesn't exist.

```python
fruits = ["apple", "banana", "cherry"]
print(fruits[3])  # ERROR! Only indices 0, 1, 2 exist

# Fix:
print(fruits[2])  # "cherry" (remember, counting starts at 0!)
```

**How to fix:** Remember that Python counts from 0. A list of 3 items has indices 0, 1, 2.

### Infinite Loop

**What it means:** Your program runs forever.

```python
# This never stops!
x = 1
while x < 10:
    print(x)
    # Forgot to increase x!

# Fix:
x = 1
while x < 10:
    print(x)
    x = x + 1  # Now x eventually reaches 10
```

**How to fix:** Make sure something changes in your loop that will eventually make the condition False. Press `Ctrl+C` to stop an infinite loop.

## Step 2: The Debugging Checklist

Before asking for help, go through this checklist:

- [ ] **Read the error message** - What line? What type of error?
- [ ] **Check spelling** - Did you type variable names correctly?
- [ ] **Check punctuation** - All parentheses, colons, quotes matched?
- [ ] **Check indentation** - Is everything aligned properly?
- [ ] **Check types** - Are you mixing strings and numbers?
- [ ] **Add print statements** - What values does your code actually have?
- [ ] **Re-read your code slowly** - Line by line, what does it do?

## Step 3: Print Statement Debugging

When you can't figure out what's wrong, add `print()` statements to see what's happening:

```python
def calculate_grade(score):
    print(f"DEBUG: score = {score}")  # What's the actual value?
    
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    # ... etc
    
    print(f"DEBUG: grade = {grade}")  # What grade was assigned?
    return grade
```

This helps you see what your program is actually doing vs. what you thought it was doing.

## Step 4: Rubber Duck Debugging

This sounds silly, but it works!

1. Get a rubber duck (or stuffed animal, or just imagine one)
2. Explain your code to the duck, line by line
3. Tell the duck what each line should do
4. Often, you'll find the bug while explaining!

Why does this work? Explaining forces you to think carefully about what your code actually does, not what you assume it does.

## Step 5: Take a Break

Seriously! Sometimes the best debugging technique is:

1. Save your work
2. Walk away for 10-15 minutes
3. Get a snack or drink
4. Come back with fresh eyes

Your brain keeps working on problems in the background. Many programmers solve bugs right after coming back from a break.

## Step 6: Simplify

If something isn't working, try making it simpler:

```python
# This doesn't work and you don't know why:
for i in range(len(items)):
    if items[i] > threshold and items[i] < maximum:
        result = process(items[i]) * modifier + offset
        output.append(result)

# Simplify to find the problem:
for i in range(len(items)):
    print(f"i = {i}, item = {items[i]}")  # Just print for now
```

Get the simple version working, then add complexity back one piece at a time.

## Step 7: Ask for Help (The Right Way)

If you've tried everything and you're still stuck, it's time to ask for help. Here's how to ask good questions:

### The Perfect Help Request

```
I'm trying to: [what you're trying to do]

Here's my code:
[paste your code]

I expected: [what you thought would happen]

But instead: [what actually happened]

I already tried: [what you've attempted]
```

### Example Good Question

```
I'm trying to make a guessing game that gives the player 3 tries.

Here's my code:
def play_game():
    secret = 7
    for i in range(3):
        guess = input("Guess: ")
        if guess == secret:
            print("You win!")
            return
    print("You lose!")

I expected the game to say "You win!" when I type 7.

But instead it always says "You lose!" even when I guess correctly.

I already tried changing the secret number and printing the guess value.
```

This gives the helper everything they need to help you quickly.

### Bad Questions (Don't Do This)

```
❌ "My code doesn't work"
❌ "Help"
❌ "Why is Python broken?"
❌ [sends screenshot of screen with no explanation]
```

These waste time and make it hard for anyone to help you.

## Common Gotchas to Remember

### Gotcha 1: `input()` Always Returns a String

```python
age = input("How old? ")  # age is "12", not 12
age = int(input("How old? "))  # NOW age is 12
```

### Gotcha 2: `=` vs `==`

```python
if score = 100:   # WRONG - this sets score to 100
if score == 100:  # RIGHT - this checks if score is 100
```

### Gotcha 3: Indentation Matters

```python
if score > 50:
    print("You passed!")
    print("Great job!")    # This is inside the if
print("Game over")         # This is outside the if (always runs)
```

### Gotcha 4: Counting Starts at 0

```python
letters = ["a", "b", "c"]
# letters[0] is "a"
# letters[1] is "b"
# letters[2] is "c"
# letters[3] is ERROR!
```

### Gotcha 5: Changing a Loop Variable Doesn't Affect the Loop

```python
for i in range(5):
    i = 100  # This doesn't change anything
    print(i)  # Prints 100, but loop still runs 5 times
```

## Building Your Bug-Finding Skills

Every bug you fix makes you better at fixing bugs. Keep track of bugs you've fixed:

```markdown
## Bugs I've Fixed

### Bug: Program crashed with NameError
- Problem: Misspelled variable `score` as `scroe`
- Lesson: Check spelling when I see NameError!

### Bug: Wrong answer even with correct guess
- Problem: Comparing string to integer (input() returns string)
- Lesson: Always convert input to int when expecting numbers

### Bug: Loop ran forever
- Problem: Forgot to increment counter
- Lesson: Make sure something changes that will eventually end the loop
```

Over time, you'll recognize common problems instantly!

## Resources for Learning More

- **Python Documentation:** [docs.python.org](https://docs.python.org/3/) - The official reference
- **W3Schools Python:** [w3schools.com/python](https://www.w3schools.com/python/) - Simple tutorials
- **Stack Overflow:** [stackoverflow.com](https://stackoverflow.com) - Search for errors (someone else had the same problem!)

## Remember

1. **Errors are normal** - Even expert programmers see them constantly
2. **Error messages help you** - Read them carefully
3. **Debugging is a skill** - You get better with practice
4. **Taking breaks helps** - Fresh eyes catch bugs
5. **Ask for help well** - Good questions get better answers

When you fix a bug yourself, you learn WAY more than when someone fixes it for you. Embrace the struggle!

---

*You've got this. Every bug you squash makes you a better programmer.*
