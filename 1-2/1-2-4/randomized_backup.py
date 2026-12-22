# add turtle as the first step
import turtle as trtl

import random as rand

painter = trtl.Turtle()
painter.speed(0)
wn = trtl.Screen()
painter.left(90)
painter.pensize(5)
maze_runner = trtl.Turtle()
maze_runner.penup()
maze_runner.goto(-40, -40)
num_walls = 25
wall_length = 15
increment = 15
door_length = 20

font_setup = ("Arial",20, "normal")
timer = 3
counter_interval = 1000   #1000 represents 1 second
timer_up = False

counter =  trtl.Turtle()
counter.penup()
counter.hideturtle()
counter.goto(-200, 200)


def draw_door(distance):
    painter.forward(distance)
    painter.penup()
    painter.forward(increment * 2)
    painter.pendown()

def draw_barrier(distance):
    painter.forward(distance)
    painter.left(90)
    painter.forward(increment * 2)
    painter.backward(increment * 2)
    painter.right(90)


def up():
    maze_runner.setheading(90)
    maze_runner.forward(10)

def down():
    maze_runner.setheading(270)
    maze_runner.forward(10)


def left():
    maze_runner.setheading(180)
    maze_runner.forward(10)

def right():
    maze_runner.setheading(0)
    maze_runner.forward(10)

def countdown():
  global timer, timer_up
  counter.clear()
  if timer <= 0:
    counter.write("Time's Up", font=font_setup)
    timer_up = True
  else:
    counter.write("Timer: " + str(timer), font=font_setup)
    timer -= 1
    counter.getscreen().ontimer(countdown, counter_interval)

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

            # Draw the door
            draw_door(door_start)

            # Draw the Barrier
            draw_barrier(barrier_start - door_start - (increment * 2))

            # Draw the rest of the wall
            painter.forward(wall_length - barrier_start)

        else:

            # draw barrier
            draw_barrier(barrier_start)

            # draw the door

            draw_door(door_start - barrier_start)

            # draw the rest of the wall
            painter.forward(wall_length - door_start - (increment * 2))



    else:
        painter.forward(wall_length)

painter.left(90)

painter.hideturtle()
wn.onkeypress(up, "w")
wn.onkeypress(left, "a")
wn.onkeypress(down, "s")
wn.onkeypress(right, "d")

wn.listen()
wn.ontimer(countdown, counter_interval)
wn.mainloop()