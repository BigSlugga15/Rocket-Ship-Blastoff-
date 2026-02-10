import turtle

# Setup the screen
screen = turtle.Screen()
screen.setup(width=600, height=400)
screen.title("Rocket Launch Pad")

# Register the rocket gif
rocket_shape = "Rocket_small.gif"
screen.addshape(rocket_shape)
screen.tracer(0)

t = turtle.Turtle()
t.speed(0)
t.penup()

# 1. Fill in the top 85% as the sky
t.goto(-300, 200) #
t.begin_fill()
t.color("#87CEEB") 
for _ in range(2):
    t.forward(600)
    t.right(90)
    t.forward(340) 
    t.right(90)
t.end_fill()
'''
# 2. Fill in the bottom 15% as the ground
t.goto(-300, -140) 
t.begin_fill()
t.color("#228B22") 
for _ in range(2):
    t.forward(600)
    t.right(90)
    t.forward(60) 
    t.right(90)
t.end_fill()

# 3. Make the launch tower
t.goto(-200, -140)
t.setheading(0)
t.begin_fill()
t.color("#808080") 
for _ in range(2):
    t.forward(40)   
    t.left(90)
    t.forward(250)  
    t.left(90)
t.end_fill()

# 4. Make the launchpad
t.goto(-200, -140)
t.begin_fill()
t.color("#404040")
for _ in range(2):
    t.forward(150)
    t.left(90)
    t.forward(15)
    t.left(90)
t.end_fill()

# 5. Place the rocket
rocket = turtle.Turtle()
rocket.hideturtle()
rocket.penup()
rocket.goto(-110, -46)
rocket.shape(rocket_shape)
rocket.showturtle()

#6. Refresh the screen
screen.update()
screen.tracer(1)

#7. Rocket launch function
def launch_on_click(x, y):
    while rocket.ycor() < 300:
        rocket.sety(rocket.ycor() + 2)

#8. Use the function
screen.onclick(launch_on_click)'''

t.hideturtle()
screen.mainloop()