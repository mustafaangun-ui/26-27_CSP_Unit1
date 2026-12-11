#   a123_apple_1.py
import turtle as trtl
import random as rand

#-----setup-----
apple_image = "apple.gif" # Store the file name of your shape

wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)
wn.addshape(apple_image) # Make the screen aware of the new file
wn.bgpic("background.gif")

ground_height = -200
apple = trtl.Turtle()
apple.penup()

drawer = trtl.Turtle()
drawer.penup()
drawer.hideturtle()
drawer.goto(0, 100)

letter_list = ["A","B","C","D","E","F","G","H","I","J","K","L", "M","N","O",
               "P","Q","R","S","T","U", "V", "W", "X", "Y", "Z"]

current_letter = rand.choice(letter_list)

#-----functions-----
#TODO Create a function that takes a turtle as its parameter and gives that turtle (apple)
# a new location on the tree, only if the list of letters is not empty. Associate the
# turtle with a new letter selected at random from the list of letters
def reset_apple(active_apple):
    # Global variables
    global current_letter, letter_list
    # Check if there are letters in the list
    if len(letter_list) != 0:
        # Move to a new random location
        active_apple.goto(rand.randint(-400, 400), rand.randint(200, 400))
        # Change the letter
        current_letter = rand.choice(letter_list)
        # Draw the new apple and letter
        draw_apple(active_apple, current_letter)

# given a turtle, set that turtle to be shaped by the image file
def draw_apple(active_apple, current_letter):
  active_apple.shape(apple_image)
  active_apple.showturtle()
  draw_letter(current_letter)
  wn.update()


def drop_apple():
    wn.tracer(True)
    # drop to the ground
    apple.goto(apple.xcor(), ground_height)
    # clear the letter
    drawer.clear()
    # hide the turtle
    apple.hideturtle()
    # don't show the apple reset
    wn.tracer(False)
    # reset the apple
    reset_apple(apple)


def draw_letter(current_letter):
    drawer.color("white")
    drawer.write(current_letter, font=("Arial", 74, "bold"))

def type_a():
    if current_letter == "A":
        drop_apple()

def type_b():
    if current_letter == "B":
        drop_apple()

def type_c():
    if current_letter == "C":
        drop_apple()


def type_d():
    if current_letter == "D":
        drop_apple()


def type_e():
    if current_letter == "E":
        drop_apple()


def type_f():
    if current_letter == "F":
        drop_apple()


def type_g():
    if current_letter == "G":
        drop_apple()


def type_h():
    if current_letter == "H":
        drop_apple()


def type_i():
    if current_letter == "I":
        drop_apple()


def type_j():
    if current_letter == "J":
        drop_apple()


def type_k():
    if current_letter == "K":
        drop_apple()


def type_l():
    if current_letter == "L":
        drop_apple()


def type_m():
    if current_letter == "M":
        drop_apple()


def type_n():
    if current_letter == "N":
        drop_apple()


def type_o():
    if current_letter == "O":
        drop_apple()


def type_p():
    if current_letter == "P":
        drop_apple()


def type_q():
    if current_letter == "Q":
        drop_apple()


def type_r():
    if current_letter == "R":
        drop_apple()


def type_s():
    if current_letter == "S":
        drop_apple()


def type_t():
    if current_letter == "T":
        drop_apple()


def type_u():
    if current_letter == "U":
        drop_apple()


def type_v():
    if current_letter == "V":
        drop_apple()


def type_w():
    if current_letter == "W":
        drop_apple()


def type_x():
    if current_letter == "X":
        drop_apple()

def type_z():
    if current_letter == "Z":
        drop_apple()


#-----function calls-----
draw_apple(apple, current_letter)

# Method for keybinding a
wn.onkeypress(drop_apple, "a")
wn.onkeypress(drop_apple, "b")
wn.onkeypress(drop_apple, "c")
wn.onkeypress(drop_apple, "d")
wn.onkeypress(drop_apple, "e")
wn.onkeypress(drop_apple, "f")
wn.onkeypress(drop_apple, "g")
wn.onkeypress(drop_apple, "h")
wn.onkeypress(drop_apple, "i")
wn.onkeypress(drop_apple, "j")
wn.onkeypress(drop_apple, "k")
wn.onkeypress(drop_apple, "l")
wn.onkeypress(drop_apple, "m")
wn.onkeypress(drop_apple, "n")
wn.onkeypress(drop_apple, "o")
wn.onkeypress(drop_apple, "p")
wn.onkeypress(drop_apple, "q")
wn.onkeypress(drop_apple, "r")
wn.onkeypress(drop_apple, "s")
wn.onkeypress(drop_apple, "t")
wn.onkeypress(drop_apple, "u")
wn.onkeypress(drop_apple, "v")
wn.onkeypress(drop_apple, "w")
wn.onkeypress(drop_apple, "x")
wn.onkeypress(drop_apple, "y")
wn.onkeypress(drop_apple, "z")

# Watches for event to respond to
wn.listen()


wn.mainloop()