
import turtle
import random

# Screen setup 
sc = turtle.Screen()
sc.setup(900, 600)
sc.bgcolor("#01011B")
sc.title("Desert Night")

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

# Draw stars
pen.penup()
for i in range(150):
    x = random.randint(-430, 430)
    y = random.randint(-280, 280)

    pen.goto(x, y)
    pen.color(random.choice(["white", "#FFF4C2", "#D6E4FF"]))
    pen.dot(random.randint(2, 4))


def rectangle(c, w, h):
    pen.color(c)
    pen.begin_fill()

    for r in range(2):
        pen.forward(w)
        pen.right(90)
        pen.forward(h)
        pen.right(90)

    pen.end_fill()


def jump(x, y):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()


def main():

    # Desert ground
    jump(-450, -150)
    rectangle("#A6782A", 900, 200)

    # Moon
    jump(250, 150)
    pen.color("#F6F1D5")
    pen.begin_fill()
    pen.circle(65)
    pen.end_fill()

    # Crescent effect
    jump(280, 175)
    pen.color("#01011B")
    pen.begin_fill()
    pen.circle(65)
    pen.end_fill()

    
    # Triangular sand dune (bigger and more to the left)
    jump(-260, -150)
    pen.setheading(0)
    pen.color("#F1B54E")
    pen.begin_fill()
    pen.goto(-140, 130)
    pen.goto(-20, -150)
    pen.goto(-260, -150)
    pen.end_fill()

    # Stripes on the sand dune
    pen.color("#C47D28")
    pen.pensize(3)

    jump(-225, -70)
    pen.goto(-55, -70)

    jump(-209, -30)
    pen.goto(-71, -30)

    jump(-192, 10)
    pen.goto(-88, 10)

    jump(-175, 50)
    pen.goto(-105, 50)

    jump(-157, 90)
    pen.goto(-123, 90)

    pen.pensize(1)


    #  cactus
    pen.right(90)
    jump(250, -150)
    pen.color("#317A1B")
    pen.begin_fill()
    pen.left(180)
    pen.forward(60)
    pen.right(90)
    pen.forward(30)
    pen.circle(10, 90)
    pen.forward(50)
    pen.circle(20, 180)
    pen.forward(30)
    pen.circle(-10, 90)
    pen.right(90)
    pen.forward(90)
    pen.circle(20, 180)
    pen.forward(90)
    pen.right(90)
    pen.circle(-10, 90)
    pen.forward(30)
    pen.circle(20, 180)
    pen.forward(60)
    pen.circle(10, 90)
    pen.forward(50)
    pen.right(90)
    pen.forward(50)
    pen.end_fill()


main()

turtle.mainloop()
