# Turtle Graphics

Time for something visual and fun! Turtle graphics lets you draw pictures by giving commands to a "turtle" that moves around the screen with a pen.

If you've used Scratch, this will feel familiar - it's just like moving a sprite around!

## What is Turtle?

Imagine a turtle sitting in the middle of your screen holding a pen. You can tell it to:
- Move forward or backward
- Turn left or right
- Pick up or put down the pen
- Change the pen color

Whatever path the turtle walks, it draws!

## Your First Turtle Program

Create a new file called `turtle_start.py`:

```python
import turtle

# Create a turtle named "t"
t = turtle.Turtle()

# Move forward 100 pixels
t.forward(100)

# Turn right 90 degrees
t.right(90)

# Move forward again
t.forward(100)

# Keep the window open until you click
turtle.done()
```

Run it! You should see a window pop up with an "L" shape.

**Scratch Connection:**

| Scratch Block | Python Turtle |
|---------------|---------------|
| move (10) steps | `t.forward(10)` |
| turn ↻ (15) degrees | `t.right(15)` |
| turn ↺ (15) degrees | `t.left(15)` |
| pen down | `t.pendown()` |
| pen up | `t.penup()` |
| go to x: (0) y: (0) | `t.goto(0, 0)` |
| set pen color to | `t.pencolor("red")` |

## 🟢 Try It: Draw a Square

Can you make the turtle draw a square? 

Hint: A square has 4 sides and 4 right angles (90 degrees).

```python
import turtle

t = turtle.Turtle()

# Draw a square - you write this part!
# Forward, turn, forward, turn... (4 times)



turtle.done()
```

## Using Loops for Shapes

Drawing a square with 4 separate commands is tedious. Let's use a loop!

```python
import turtle

t = turtle.Turtle()

# Draw a square with a loop
for i in range(4):
    t.forward(100)
    t.right(90)

turtle.done()
```

Much better! Now let's get creative.

## 🟢 Try It: Different Shapes

Try changing the numbers to make different shapes:

```python
import turtle

t = turtle.Turtle()
t.speed(0)  # Fastest speed

sides = 6  # Change this number!
angle = 360 / sides

for i in range(sides):
    t.forward(100)
    t.right(angle)

turtle.done()
```

Try:
- `sides = 3` (triangle)
- `sides = 5` (pentagon)
- `sides = 8` (octagon)
- `sides = 36` (looks like a circle!)

## Adding Colors

Make your drawings colorful!

```python
import turtle

t = turtle.Turtle()
t.speed(0)

# Set colors
t.pencolor("blue")       # Pen color
t.fillcolor("yellow")    # Fill color

# Start filling
t.begin_fill()

for i in range(4):
    t.forward(100)
    t.right(90)

# Stop filling
t.end_fill()

turtle.done()
```

### Color Options

You can use color names:
```python
t.pencolor("red")
t.pencolor("blue")
t.pencolor("green")
t.pencolor("purple")
t.pencolor("orange")
t.pencolor("pink")
```

Or RGB values (red, green, blue from 0-1):
```python
turtle.colormode(255)  # Use 0-255 instead of 0-1
t.pencolor(255, 128, 0)  # Orange
```

## 🟡 Stretch: Rainbow Square

Draw a square where each side is a different color!

```python
import turtle

t = turtle.Turtle()
t.speed(0)
t.pensize(5)  # Thicker line

colors = ["red", "blue", "green", "orange"]

for i in range(4):
    t.pencolor(colors[i])
    t.forward(100)
    t.right(90)

turtle.done()
```

---

# Fun Algorithms: Math Made Beautiful

Now for the really cool stuff! These algorithms use simple math to create stunning visual patterns.

## Spirograph Pattern

Remember those spirograph toys? We can make them with code!

```python
import turtle

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")  # Black background
t.pencolor("cyan")

for i in range(360):
    t.forward(i)
    t.right(59)  # Try different angles!

turtle.done()
```

### 🟢 Try It: Experiment with Spirographs

Change these values and see what happens:
- Change `59` to other numbers (try 60, 91, 121, 144)
- Change `360` to draw more or fewer lines
- Change the color

```python
import turtle

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")

# Rainbow spirograph!
colors = ["red", "orange", "yellow", "green", "cyan", "blue", "purple"]

for i in range(360):
    t.pencolor(colors[i % len(colors)])  # Cycle through colors
    t.forward(i)
    t.right(59)

turtle.done()
```

## Star Patterns

Draw beautiful star shapes:

```python
import turtle

t = turtle.Turtle()
t.speed(0)
t.pencolor("gold")
turtle.bgcolor("navy")

# 5-pointed star
for i in range(5):
    t.forward(200)
    t.right(144)  # The magic angle for a 5-point star!

turtle.done()
```

### 🟡 Stretch: Multiple Stars

Draw stars of different sizes:

```python
import turtle

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")

colors = ["red", "orange", "yellow", "white", "cyan"]

for size in [200, 160, 120, 80, 40]:
    t.pencolor(colors.pop())  # Get next color
    for i in range(5):
        t.forward(size)
        t.right(144)

turtle.done()
```

## The Sierpinski Triangle (Fractal)

This is a famous mathematical pattern called a **fractal**. It uses **recursion** - a function that calls itself!

```python
import turtle

def sierpinski(t, size, depth):
    """Draw a Sierpinski triangle."""
    if depth == 0:
        # Base case: draw a filled triangle
        t.begin_fill()
        for i in range(3):
            t.forward(size)
            t.left(120)
        t.end_fill()
    else:
        # Recursive case: draw 3 smaller triangles
        sierpinski(t, size/2, depth-1)
        t.forward(size/2)
        sierpinski(t, size/2, depth-1)
        t.backward(size/2)
        t.left(60)
        t.forward(size/2)
        t.right(60)
        sierpinski(t, size/2, depth-1)
        t.left(60)
        t.backward(size/2)
        t.right(60)

# Setup
t = turtle.Turtle()
t.speed(0)
t.penup()
t.goto(-200, -150)
t.pendown()
t.fillcolor("purple")

# Draw it!
sierpinski(t, 400, 4)  # Try changing 4 to 1, 2, 3, 5

turtle.done()
```

**What's happening:** The triangle keeps breaking into smaller triangles. That's what makes fractals so cool - the same pattern appears at every scale!

## Recursive Tree (Fractal)

This algorithm draws a tree by having branches split into smaller branches:

```python
import turtle

def draw_tree(t, branch_length, depth):
    """Draw a fractal tree."""
    if depth == 0:
        return
    
    # Draw this branch
    t.forward(branch_length)
    
    # Draw right subtree
    t.right(30)
    draw_tree(t, branch_length * 0.7, depth - 1)
    
    # Draw left subtree
    t.left(60)
    draw_tree(t, branch_length * 0.7, depth - 1)
    
    # Go back to where we started
    t.right(30)
    t.backward(branch_length)

# Setup
t = turtle.Turtle()
t.speed(0)
t.left(90)  # Point up
t.penup()
t.goto(0, -200)
t.pendown()
t.pencolor("brown")

# Draw the tree
draw_tree(t, 100, 8)  # Try different depths!

turtle.done()
```

### 🟡 Stretch: Colorful Tree

Make the tree green at the tips (leaves):

```python
import turtle

def draw_tree(t, branch_length, depth):
    if depth == 0:
        return
    
    # Color based on depth
    if depth <= 2:
        t.pencolor("green")
        t.pensize(1)
    else:
        t.pencolor("brown")
        t.pensize(depth)
    
    t.forward(branch_length)
    
    t.right(30)
    draw_tree(t, branch_length * 0.7, depth - 1)
    
    t.left(60)
    draw_tree(t, branch_length * 0.7, depth - 1)
    
    t.right(30)
    t.backward(branch_length)

t = turtle.Turtle()
t.speed(0)
t.left(90)
t.penup()
t.goto(0, -250)
t.pendown()

draw_tree(t, 120, 9)

turtle.done()
```

## Koch Snowflake (Fractal)

Another famous fractal - the Koch snowflake has an infinitely long perimeter but finite area!

```python
import turtle

def koch_curve(t, length, depth):
    """Draw one side of a Koch snowflake."""
    if depth == 0:
        t.forward(length)
    else:
        length = length / 3
        koch_curve(t, length, depth - 1)
        t.left(60)
        koch_curve(t, length, depth - 1)
        t.right(120)
        koch_curve(t, length, depth - 1)
        t.left(60)
        koch_curve(t, length, depth - 1)

def koch_snowflake(t, size, depth):
    """Draw a complete Koch snowflake."""
    for i in range(3):
        koch_curve(t, size, depth)
        t.right(120)

# Setup
t = turtle.Turtle()
t.speed(0)
t.penup()
t.goto(-150, 100)
t.pendown()
t.pencolor("cyan")
turtle.bgcolor("black")

# Draw snowflake
koch_snowflake(t, 300, 4)  # Try depths 0, 1, 2, 3, 4

turtle.done()
```

## Random Walk Art

This uses randomness to create unique abstract art every time!

```python
import turtle
import random

t = turtle.Turtle()
t.speed(0)
t.pensize(2)
turtle.bgcolor("black")

colors = ["red", "orange", "yellow", "green", "cyan", "blue", "purple", "pink"]

for i in range(500):
    # Pick random color
    t.pencolor(random.choice(colors))
    
    # Move forward a random amount
    t.forward(random.randint(10, 30))
    
    # Turn a random amount
    t.right(random.randint(-90, 90))
    
    # If we go too far from center, turn around
    if abs(t.xcor()) > 300 or abs(t.ycor()) > 300:
        t.right(180)

turtle.done()
```

Run it multiple times - you'll get different art each time!

## 🔴 Boss Level: Create Your Own

Now it's your turn! Here are some ideas:

1. **Olympic Rings** - 5 interlocking colored circles
2. **House** - Combine shapes to draw a house
3. **Your Name** - Draw letters using turtle movements
4. **Maze** - Draw a maze pattern
5. **Solar System** - Draw planets orbiting the sun
6. **Your Own Fractal** - Experiment with recursive patterns

### Template to Start:

```python
import turtle

t = turtle.Turtle()
t.speed(0)

# Your creative code here!



turtle.done()
```

## Turtle Cheat Sheet

### Movement
| Command | What It Does |
|---------|-------------|
| `t.forward(100)` | Move forward 100 pixels |
| `t.backward(100)` | Move backward 100 pixels |
| `t.right(90)` | Turn right 90 degrees |
| `t.left(90)` | Turn left 90 degrees |
| `t.goto(x, y)` | Go to position (x, y) |
| `t.home()` | Go to center (0, 0) |
| `t.circle(50)` | Draw circle with radius 50 |

### Pen Control
| Command | What It Does |
|---------|-------------|
| `t.penup()` | Stop drawing (pick up pen) |
| `t.pendown()` | Start drawing (put pen down) |
| `t.pensize(5)` | Set pen thickness |
| `t.pencolor("red")` | Set pen color |

### Fill
| Command | What It Does |
|---------|-------------|
| `t.fillcolor("blue")` | Set fill color |
| `t.begin_fill()` | Start recording shape to fill |
| `t.end_fill()` | Fill the recorded shape |

### Screen
| Command | What It Does |
|---------|-------------|
| `turtle.bgcolor("black")` | Set background color |
| `t.speed(0)` | Fastest drawing (0=fastest, 1=slow, 10=fast) |
| `t.hideturtle()` | Hide the turtle arrow |
| `t.showturtle()` | Show the turtle arrow |
| `turtle.done()` | Keep window open when done |

## What You Learned

- Turtle graphics is like programming a Scratch sprite
- Loops make drawing shapes easy
- Changing small numbers creates very different patterns
- **Fractals** are patterns that repeat at different scales
- **Recursion** is when a function calls itself
- Randomness can create unique art

## Next Steps

- Check out the Python `turtle` documentation for more commands
- Search for "turtle graphics projects" for more ideas
- Try recreating simple drawings you like
- Combine turtle with what you learned about functions!

---

*Save your favorite creations! You could even make a "gallery" folder to keep them all.*
