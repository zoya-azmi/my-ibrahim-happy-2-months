#FOR YOU MERI JAAN!!!!

import math
from turtle import *

def hearta(k):
    return 15 * math.sin(k) ** 3

def heartb(k):
    return 12 * math.cos(k) - 5 * \
              math.cos(2 * k) - 2 * \
              math.cos(3 * k) - \
              math.cos(4 * k)
speed(0)
bgcolor("black")
hideturtle()

penup()
goto(0,250)
color("white")
write("my heart belongs to you, my love", align="center", font=("Lucida Handwriting", 20, "normal"))
penup()
goto(hearta(0) * 20, heartb(0) * 20)
pendown()
color("red")

for i in range(6000):
    speed(0)
    goto(hearta(i) * 20, heartb(i) * 20)
    # color("red")
    # dot()  # draw a dot at the current position

goto(0,0)
done()