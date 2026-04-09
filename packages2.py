import turtle

# object tr for turtle
tr = turtle.Turtle()

# set thickness for each ring
tr.pensize(5)

tr.color("blue")
tr.penup()#penup means move the pen up
tr.goto(-110, -25)#go to means go to the position
tr.pendown()#here the pen is placed down to draw
tr.circle(45)# drawing the circle of radius 45

tr.color("black")
tr.penup()
tr.goto(0, -25)
tr.pendown()
tr.circle(45)

tr.color("red")
tr.penup()
tr.goto(110, -25)
tr.pendown()
tr.circle(45)

tr.color("yellow")
tr.penup()
tr.goto(-55, -75)
tr.pendown()
tr.circle(45)

tr.color("green")
tr.penup()
tr.goto(55, -75)
tr.pendown()
tr.circle(45)