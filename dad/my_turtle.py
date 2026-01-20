import turtle

t = turtle.Turtle()
t.speed(0)  # fastest

for i in range(360):
    t.forward(i * 0.5)
    t.right(69)  # try 59, 91, 121 for different patterns

turtle.done()