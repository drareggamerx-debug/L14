import turtle
spiral=turtle.Turtle()
spiral.color('Blue')
spiral.speed(0)
for i in range(100):
    spiral.forward(i*10)
    spiral.right(144)
turtle.done()