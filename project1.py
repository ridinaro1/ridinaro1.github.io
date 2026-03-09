'''
Project 1
CS110 Winter 2026
Riley DiNaro
'''

from turtle import *

# Setup
bgcolor("#000033")
speed(7)
pensize(4)

# Drawing the ground - a rectangle
penup()
goto(-400,-100)
pendown
color("#006600")
begin_fill()
fillcolor="#006600"
for i in range(4):
    forward(800)
    right(90)
    forward(50)
end_fill()

# Change penspeed
speed(2)

# Draw a moon
penup()
goto(-50,200)
pendown()
color("#ffffff")
begin_fill()
fillcolor="#ffffff"
circle(50)
end_fill()

# Draw a roof - a triangle
penup()
goto(50,0)
pendown
color("#ff0066")
begin_fill()
fillcolor="#ff0066"
for i in range(3):
    forward(100)
    left(120)
end_fill()

# Draw the house base - a square
color("#ff9900")
begin_fill()
fillcolor="#ff9900"
for i in range(4):
    forward(100)
    right(90)
end_fill()

# Gettting the current turtle position
current=position()

# Conditional statement to set background color 
if current[0]>0:
    bgcolor("#00ccff")

# Conditional statement to change moon to sun
    penup()
    goto(-50,200)
    pendown()
    color("#ffff00")
    begin_fill()
    fillcolor="#ffff00"
    circle(50)
    end_fill()
else:
    bgcolor("#000033")

hideturtle()

done()
