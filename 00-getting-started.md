# Getting Started

Before we can write code, we need to set up your computer. Don't worry - this only takes a few minutes!

## Step 1: Make Sure Python is Installed

Python is the programming language we'll use. Let's check if it's already installed.

### Check for Python

1. Open a terminal (in Cursor, press `` Ctrl+` `` or go to **View → Terminal**)
2. Type this and press Enter:

```
python --version
```

You should see something like `Python 3.11.5` (the numbers might be different).

**If you see an error instead:**
- Ask a parent to help you install Python from [python.org](https://www.python.org/downloads/)
- Make sure to check "Add Python to PATH" during installation!

## Step 2: Create Your First Program

Let's write the classic first program that every programmer writes!

1. In Cursor, create a new file called `hello.py`
2. Type this code (don't copy-paste - typing helps you learn!):

```python
print("Hello, World!")
```

3. Save the file (Ctrl+S)
4. Run it! In the terminal, type:

```
python hello.py
```

You should see:
```
Hello, World!
```

🎉 **Congratulations!** You just wrote and ran your first Python program!

## Step 3: Play Around

Now let's have some fun. Try changing your program:

```python
print("Hello, World!")
print("My name is James!")
print("I am learning to code!")
```

Run it again. What do you see?

### 🟢 Try It: Make It Yours

Change the messages to say whatever you want! Try:
- Your favorite game
- Your pet's name
- A joke

### 🟡 Stretch: Multiple Lines

What happens if you add 10 print statements? Try it!

## The "Print and Play" Mindset

Here's a secret that great programmers know: **the best way to learn is to experiment**.

Whenever you're not sure what something does:
1. Try it
2. See what happens
3. Change something
4. Try again

There's no "wrong" way to experiment. The worst thing that can happen is an error message, and those are just clues to help you fix things.

## What's Happening?

Let's break down what you just did:

| What You Typed | What It Means |
|----------------|---------------|
| `print` | A command that shows text on the screen |
| `(` and `)` | Parentheses hold what you want to print |
| `"Hello, World!"` | The text you want to show (in quotes) |

**Scratch Connection:** `print()` in Python is like the "say" block in Scratch!

```
┌──────────────────┐         
│ say "Hello!"     │  ←  Scratch
└──────────────────┘         

print("Hello!")       ←  Python
```

## Common Mistakes (and How to Fix Them)

### Mistake 1: Forgetting the quotes

```python
# ❌ Wrong
print(Hello World)

# ✅ Right
print("Hello World")
```

### Mistake 2: Forgetting the parentheses

```python
# ❌ Wrong
print "Hello World"

# ✅ Right
print("Hello World")
```

### Mistake 3: Using the wrong quotes

```python
# ❌ Wrong (curly quotes from Word)
print("Hello World")

# ✅ Right (straight quotes)
print("Hello World")
```

## Your Coding Environment

You're using **Cursor**, which is a special code editor with AI built in. Here's what you need to know:

| What | How |
|------|-----|
| Create a new file | Ctrl+N, then Ctrl+S to save with a name |
| Save your work | Ctrl+S (do this often!) |
| Open the terminal | Ctrl+` (backtick, next to the 1 key) |
| Run your program | In terminal: `python filename.py` |

## Checkpoint

Before moving on, make sure you can:

- [ ] Open the terminal in Cursor
- [ ] Create a new `.py` file
- [ ] Type a `print()` statement
- [ ] Save and run your program
- [ ] See output in the terminal

All done? Head to `01-python-basics.md` for the next lesson!

---

## 🔴 Boss Level: ASCII Art

Can you use multiple `print()` statements to draw a picture? Try making:

```
  /\_/\  
 ( o.o ) 
  > ^ <
```

Hint: You'll need to be clever with some characters. If something doesn't work, that's part of the puzzle!
