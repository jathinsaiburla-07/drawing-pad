import turtle

screen = turtle.Screen()
screen.title("Drawing Pad")

pen = turtle.Turtle()
pen.speed(0)
pen.pensize(3)

def draw(x, y):
    pen.goto(x, y)

pen.ondrag(draw)

screen.mainloop()