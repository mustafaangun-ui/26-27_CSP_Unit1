# add turtle as the first step
import turtle as trtl

import random as rand

painter = trtl.Turtle()

wn = trtl.Screen()

painter.pensize(5)

num_walls = 25
wall_length = 15
increment = 15
door_length = 20


def draw_door():
    painter.penup()
    painter.forward(increment * 2)
    painter.pendown()

for x in range(num_walls):
    painter.left(90)
    wall_length += increment

    if x > 4:
        door_start = rand.randint(0, wall_length - (increment * 2))
        painter.forward(door_start)
        draw_door()

        # 40 past the door
        painter.forward(40)


        # Barrier Drawn
        painter.left(90)
        painter.forward(increment*2)
        painter.backward(increment*2)
        painter.right(90)

        painter.forward(wall_length - door_start - 10 - (increment * 2) - 40)
    else:
        painter.forward(wall_length)

painter.left(90)

painter.hideturtle()

wn.mainloop()