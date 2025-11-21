import random
import turtle as turtle_module

turtle_module.colormode(255)
t = turtle_module.Turtle()
t.speed("fastest")
t.hideturtle()

color_list = [(249, 248, 243), (250, 245, 248), (243, 250, 246), (241, 246, 250), (234, 225, 83), (195, 8, 69),
              (231, 54, 132), (194, 164, 15), (112, 178, 214), (199, 77, 15), (216, 162, 101), (34, 187, 112),
              (29, 104, 167), (14, 23, 64), (20, 29, 168), (212, 136, 175), (231, 224, 7), (197, 34, 130),
              (15, 181, 210), (231, 167, 197), (126, 189, 163), (10, 48, 29), (40, 131, 75),
              (141, 217, 203), (61, 22, 10), (60, 13, 27), (108, 91, 210), (235, 64, 34),
              (131, 217, 230), (183, 17, 9)]

t.penup()

# -----------------------------
# ⭐ Move to bottom-left corner
# -----------------------------
screen = turtle_module.Screen()
start_x = -screen.window_width() // 2 + 20
start_y = -screen.window_height() // 2 + 20
t.goto(start_x, start_y)

# Draw grid
number_of_dots = 100

for dot_count in range(1, number_of_dots + 1):
    t.dot(20, random.choice(color_list))
    t.forward(50)

    if dot_count % 10 == 0:
        t.setheading(90)
        t.forward(50)
        t.setheading(180)
        t.forward(50 * 10)
        t.setheading(0)

screen.exitonclick()
