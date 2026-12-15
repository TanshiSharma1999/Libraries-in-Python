import turtle

sc=turtle.Screen()
sc.bgcolor("#01011B")

pen=turtle.Turtle()
pen.speed(0)
def rectangle(c,w,h):
    pen.begin_fill()
    pen.color(c)
    for r in range(2):
        pen.forward(w)
        pen.right(90)
        pen.forward(h)
        pen.right(90)
    pen.end_fill()



def jump(x,y):
    pen.up()
    pen.goto(x,y)
    pen.down()
def main():
    jump(-400,-150)
    rectangle("#A6782A",800,200)
    #moon
    jump(250,120)
    pen.color("#F6F1D5")
    pen.begin_fill()
    pen.circle(70)
    pen.end_fill()
    pen.color("#01011B")
    jump(290,150)
    pen.begin_fill()
    pen.circle(70)
    pen.end_fill()
    #sand dunes
    jump(0,-150)
    pen.color("#F1B54E")
    pen.left(90)
    pen.begin_fill()
    pen.circle(130,180)
    pen.end_fill()
    #cactus
    jump(250,-150)
    pen.color("#5b6f55")
    pen.begin_fill()
    pen.left(180)
    pen.forward(60)
    pen.right(90)
    pen.forward(30)
    pen.circle(10,90)
    pen.forward(50)
    pen.circle(20,180)
    pen.forward(30)
    pen.circle(-10,90)
    pen.right(90)
    pen.forward(90)
    # pen.right(90)
    # pen.forward(30)
    pen.circle(20,180)
    pen.forward(90)
    pen.right(90)
    pen.circle(-10,90)
    pen.forward(30)
    pen.circle(20,180)
    pen.forward(60)
    # pen.right(-90)
    pen.circle(10,90)
    pen.forward(50)
    pen.right(90)
    pen.forward(50)
    # pen.right(90)
    # pen.forward(50)
    pen.end_fill()



# scode=input("Enter code:")
# if scode=="turtles":
#     main()
# else:
#     print("Go away you imposter!")
main()
turtle.mainloop()