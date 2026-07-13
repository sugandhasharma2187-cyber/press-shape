from turtle import*
sc=Screen()
sc.bgcolor("white")
pen=Turtle()

def right():
    for i in range(4):
        pen.forward(20)
        pen.left(90)

def left():
    for i in range(2):
        pen.forward(120)
        pen.right(90)
        pen.forward(10)
        pen.right(90)


sc.listen()
sc.onkey(left,"Left")
sc.onkey(right,"Right")

done()

