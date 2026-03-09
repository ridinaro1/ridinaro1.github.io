'''

Riley DiNaro

Daytime house scene with a sun and a stop sign closer in the foreground than the house.

'''

# loads the Turtle graphics module, which is a built-in library in Python

import turtle
import math

def setup_turtle():
    #Initialize turtle with standard settings
    t=turtle.Turtle()
    t.speed(20) # Fastest speed
    screen = turtle.Screen()
    screen.title("Turtle Graphics Assignment")
    return t, screen

def draw_rectangle(t, width=10, height=100, fill_color="#808080"):
    #Draw a rectangle to make the stop sign post
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_square(t, size=100, fill_color="#008080"):
    #Draw a square to make the base of the house, fill it with teal
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_triangle(t, size=150, fill_color="#800080"):
    #Draw a triangle to make a roof for the house, fill it with purple
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    if fill_color:
        t.end_fill()

def draw_circle(t, radius=30, fill_color="#FFFF00"):
    #Draw a circle and fill with yellow to act as the sun
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
        t.circle(radius)
    if fill_color:
        t.end_fill()

def draw_polygon(t, sides=8, size=20, fill_color="#FF0000"):
    #Draw a polygon and fill it with red to make a stop sign face
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    angle = 360 / sides
    for _ in range(sides):
        t.forward(size)
        t.right(angle)
    if fill_color:
        t.end_fill()

def draw_rectangle(t, width=500, height=100, fill_color="#008000"):
    #Draw a rectangle with green fill to act as the ground
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    if fill_color:
        t.end_fill()

def jump_to(t, x=0, y=0):

    """Move turtle without drawing"""
    t.penup()
    t.goto(x, y)
    t.pendown()
    
def draw_scene(t):
    """Draw a colorful scene with various shapes"""
    # Set background color
    screen = t.getscreen()
    screen.bgcolor("#00BBFF")

# This is the main() function that starts off the execution
def main():
    t, screen = setup_turtle()
    draw_scene(t)
    draw_square(t,150,"#008080")
    draw_triangle(t,150,"#800080")
    jump_to(t,200, 200)
    draw_circle(t,50,"#FFFF00")
    jump_to(t,-400,-150)
    draw_rectangle(t,800,400,"#008000")
    jump_to(t,-200, -50)
    draw_polygon(t, 8, 20, "#FF0000")
    jump_to(t,-195,-98)
    draw_rectangle(t, 10, 60, "#808080")
    screen.mainloop()

# if this script is executed, call the main() function
# meaning when is file is run directly
if __name__ == "__main__":
    main()