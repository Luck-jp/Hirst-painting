import colorgram

rgb_colors = []
colors = colorgram.extract(r'C:\Users\nishc\Documents\Luck\Python\bootcamp\Day-18 [int]\Hirst project\hirst-1.jpg', 30)

for color in colors:
    r = color.rgb.r
    g = color.rgb.g
    b = color.rgb.b
    new_color = (r, g, b)
    rgb_colors.append(new_color)


from turtle import Turtle as t, Screen, colormode
import random

colormode(255)
kage = t()
kage.penup()
kage.hideturtle()
kage.setheading(225)
kage.forward(300)
kage.setheading(0)
kage.speed("fastest")
number_of_dots = 100


for dot_count in range(1, number_of_dots + 1):    
    kage.dot(20, random.choice(rgb_colors))
    kage.forward(50)
    if dot_count % 10 == 0:
        kage.setheading(90)
        kage.forward(50)
        kage.setheading(180)
        kage.forward(500)
        kage.setheading(0)
    

screen = Screen()   
screen.exitonclick()    