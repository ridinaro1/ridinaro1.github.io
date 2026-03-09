'''

Riley DiNaro

Daytime house scene with a sun and a stop sign closer in the foreground than the house.

'''

#Loads the Turtle graphics module, which is a built-in library in Python

import turtle

def setup_turtle():
    #Sets up turtle
    t = turtle.Turtle()
    t.speed(20)  #Desired speed
    screen = turtle.Screen()
    screen.title("Turtle Graphics Assignment")
    return t, screen

def draw_polygon(t, sides, size, fill_color):
    #Draw a polygon to make the octagon of the stop sign
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    angle = 360 / sides
    for _ in range(sides):
        t.forward(size)
        t.right(angle)
    if fill_color:
        t.end_fill()

def draw_rectangle(t, width, height, fill_color):
    #Draw a rectangle for the pole of the stop sign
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

def draw_triangle(t, size, fill_color):
    #Draw a triangle for the roof of the house
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    if fill_color:
        t.end_fill()

def draw_circle(t, radius, fill_color):
    #Draw a circle for the sun 
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
        t.circle(radius)
        t.end_fill()

def draw_square(t, size, fill_color):
    #Draw a square for the base of the house
    draw_rectangle(t, size, size, fill_color)

def jump_to(t, x, y):
    #Move the turtle to the specific location without drawing something
    t.penup()
    t.goto(x, y)
    t.pendown()

def main():
    #Main function to set up the scene with all the elements for drawing
    t, screen = setup_turtle()
    screen.bgcolor("#00BBFF")
    
    #Draw ground
    jump_to(t, -400, -150)
    draw_rectangle(t, 800, 400, "#008000")

    #Draw 2 driveways
    jump_to(t, 100, -150)
    draw_rectangle(t, 150, 250, "#A9A9A9")
    jump_to(t, -150, -150)
    draw_rectangle(t, 150, 250, "#A9A9A9")
    
    #Draw house
    jump_to(t, 100, 0)
    draw_square(t, 150, "#008080")
    draw_triangle(t, 150, "#800080")

    #Draw a neighboring house
    jump_to(t, -150, 0)
    draw_square(t, 150, "#ff99cc")
    draw_triangle(t, 150, "#ff9966")

    #Draw sun
    jump_to(t, 200, 200)
    draw_circle(t, 50, "#FFFF00")
    
    #Draw stop sign
    jump_to(t, -200, -50)
    draw_polygon(t, 8, 20, "#FF0000")
    jump_to(t, -195, -98)
    draw_rectangle(t, 10, 60, "#808080")
    
    screen.mainloop()

# If this script is executed, call the main() function
if __name__ == "__main__":
    main()
