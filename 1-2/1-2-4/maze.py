# add turtle as the first step
import turtle as trtl

painter = trtl.Turtle()

wn = trtl.Screen()

painter.pensize(5)

num_walls = 25
wall_length = 15
increment = 15
door_length = 20


for x in range(num_walls):
    painter.left(90)
    wall_length += increment

    if x > 4:
        painter.forward(10)
        painter.penup()
        painter.forward(increment * 2)
        painter.pendown()
        painter.forward(wall_length - 10 - increment * 2)
    else:
        painter.forward(wall_length)

painter.left(90)
painter.hideturtle()

wn.mainloop()