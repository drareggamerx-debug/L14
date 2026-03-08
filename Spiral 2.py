import turtle
my_draw=turtle.Screen()
my_draw.bgcolor('white')
my_draw.title('Spiral Pattern')
spiral=turtle.Turtle()
size=0
for i in range(10):
    for i in range(4):
        spiral.forward(size+1)
        spiral.left(90)
        size=size-5
    size=size+1
turtle.done()