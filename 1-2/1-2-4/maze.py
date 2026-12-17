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

def draw_barrier():
    painter.left(90)
    painter.forward(increment * 2)
    painter.backward(increment * 2)
    painter.right(90)

for x in range(num_walls):
    painter.left(90)
    wall_length += increment

    if x > 4:
        door_start = rand.randint(increment * 2, wall_length - (increment * 2))
        barrier_start = rand.randint((increment *2), wall_length)

        # make it so they are not equal
        while abs(door_start - barrier_start) < (increment * 2):
            door_start = rand.randint(increment * 2, wall_length - (increment * 2))
            barrier_start = rand.randint((increment * 2), wall_length)


        # If the door is first
        if door_start < barrier_start:
            painter.forward(door_start)
            draw_door()

            # 40 past the door
            painter.forward(barrier_start)

            painter.forward(barrier_start - door_start - (increment * 2))

            # Barrier Drawn
            draw_barrier()

            painter.forward(wall_length - door_start - 10 - (increment * 2) - barrier_start)

        else:
            painter.forward(barrier_start)
            draw_barrier()

            painter.forward(door_start)

            painter.forward(door_start - barrier_start - (increment * 2))

            draw_door()

            painter.forward(wall_length - barrier_start - 10 - (increment * 2) - door_start)



    else:
        painter.forward(wall_length)

painter.left(90)

painter.hideturtle()

wn.mainloop()