import turtle
turtle.Screen().bgcolor('DarkBlue')
turtle.Screen().title('Polygon')
turtle.Screen().setup(400, 400)
polygon=turtle.Turtle()
polygon.color('yellow')
side=int(input('Enter the number of sides: '))
length=int(input('Enter the length of each side: '))
angle=360/side
for i in range(side):
    polygon.forward(length)
    polygon.left(angle)
turtle.done()