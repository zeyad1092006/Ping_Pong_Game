# import turule module
import turtle
import time

# Window
wind = turtle.Screen()
wind.title("Ping Pong by Zeyadinhoo")
wind.bgcolor("black")
wind.setup(width=800 , height=600)
wind.tracer(0) # Stop the window from updating automatically


# madrab1
madrab1 = turtle.Turtle()
madrab1.speed(0)
madrab1.shape("square")
madrab1.color("blue")
madrab1.penup()
madrab1.goto(-350 ,0)
madrab1.shapesize(stretch_wid=5 , stretch_len=1)

# madrab12
madrab2 = turtle.Turtle()  # intializes turtle objcet(shape)
madrab2.speed(0)  # set the speed of the animation
madrab2.shape("square") # set the shape of the object
madrab2.color("red")# set the color of the shape 
madrab2.shapesize(stretch_wid=5 , stretch_len=1) # set the shape size
madrab2.penup() # stop the object for drawing lines
madrab2.goto(350,0) # set the position of the object


# ball
ball = turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.color("white")
ball.penup()
ball.goto(0,0)
ball.dx = 0.3
ball.dy = 0.3

# ===========================================

# Score
score1 = 0 
score2 = 0
score = turtle.Turtle()
score.speed(0)
score.color("white")
score.penup()
score.hideturtle()
score.goto(0 , 260 )
score.write(" Player1 :0  , Player2 : 0 " , align="center" , font=("Courier" , 24 , "normal"))
# ===========================================
# funcitions

def madrab1_Up():
    y = madrab1.ycor() # set the y coordinate of madrab1
    y += 20            # set the y to increase by 20
    madrab1.sety(y)    # set the y of madrab1 to the new y coordinate

def madrab1_Down():
    y = madrab1.ycor()
    y -= 20
    madrab1.sety(y)

def madrab2_Up():
    y = madrab2.ycor()
    y += 20
    madrab2.sety(y)

def madrab2_Down():
    y = madrab2.ycor()
    y -= 20
    madrab2.sety(y)

# ==============================================


# keyboard bindings

wind.listen()  # tell the window to expect key input
wind.onkeypress(madrab1_Up , "w") # when pressing w the function madrab1_up is invoked
wind.onkeypress(madrab1_Down , "s")
wind.onkeypress(madrab2_Up , "Up")
wind.onkeypress(madrab2_Down , "Down")

# ================================================

    # Game Loop
while True:
    
    wind.update()
    
    ball.setx(ball.xcor() + ball.dx)   # ball starts at 0 and everytime loops run ----> +0.5 x axis
    ball.sety(ball.ycor() + ball.dy)   # ball starts at 0 and everytime loops run ----> +0.5 y axis


    # Border check , top border  +300px , bottom border -300px , ball is 20 px
    if ball.ycor() > 290:  # if ball is at top border
        ball.sety(290) # set y coordinate +290
        ball.dy *= -1  # reverse direction make +0.5 -----> - 0.5
        

    if ball.ycor() < -290:
        ball.sety(-290)
        ball.dy *= -1

    if ball.xcor() >390:
        ball.goto(0,0)
        ball.dx *= -1
        score1+=1
        score.clear()
        score.write(" Player1 :{}  , Player2 : {} ".format(score1,score2)   , align="center" , font=("Courier" , 24 , "normal"))

    if ball.xcor() < -390:
        ball.goto(0,0)
        ball.dx *= -1
        score2+=1
        score.clear()
        score.write(" Player1 :{}  , Player2 : {} ".format(score1,score2)   , align="center" , font=("Courier" , 24 , "normal"))

    time.sleep(0.0008)


    # ===================================

    # tasadom madrab and ball
    if (ball.xcor() > 340 and ball.xcor()<350 and ball.ycor()<madrab2.ycor()+40 and ball.ycor()>madrab2.ycor() -40):
        ball.setx(340)
        ball.dx *=-1

    
    if (ball.xcor() < -340 and ball.xcor() > -350 and ball.ycor()<madrab1.ycor()+40 and ball.ycor()>madrab1.ycor() -40):
        ball.setx(-340)
        ball.dx *=-1
       
