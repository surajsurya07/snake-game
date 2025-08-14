import turtle
import random
import time
delay=0.4
sc=0
hs=0
bodies=[]


#creating a screen
s1=turtle.Screen()
s1.title("Snack game")
s1.bgcolor("sky blue")
s1.setup(width=600,height=600)


#creating a head
h1=turtle.Turtle()
h1.shape("circle")
h1.speed(0)
h1.color("red")
h1.penup()
h1.goto(0,0)
h1.direction="stop"


#creating a food
f1=turtle.Turtle()
f1.speed(0)
f1.shape("square")
f1.color("green")
f1.penup()
f1.ht()
f1.goto(150,240)
f1.st()
f1.direction="stop"


#creating a scoreboard
sb=turtle.Turtle()
sb.ht()
sb.penup()
sb.goto(-270,270)
sb.write("score:0 | Highest score:0")


def moveup():
    if h1.direction!="Down":
        h1.direction="Up"


def moveleft():
    if h1.direction!="Right":
        h1.direction="Left"

def moveright():
    if h1.direction!="Left":
        h1.direction="Right"


def movedown():
    if h1.direction!="Up":
        h1.direction="Down"


def movestop():
    h1.direction="stop"

def move():
    if h1.direction=="Up":
        y=h1.ycor()
        h1.sety(y+20)
    if h1.direction=="Left":
        x=h1.xcor()
        h1.setx(x-20)
    if h1.direction=="Down":
        y=h1.ycor()
        h1.sety(y-20)
    if h1.direction=="Right":
        x=h1.xcor()
        h1.setx(x+20)


#event handling
s1.listen()
s1.onkey(moveup,"Up")
s1.onkey(movedown,"Down")
s1.onkey(moveleft,"Left")
s1.onkey(moveright,"Right")
s1.onkey(movestop,"space")



while True:
    s1.update() #to update screen
    #check collision with border
    if h1.xcor()>290:
        h1.setx(-290)
    if h1.xcor()<-290:
        h1.setx(290)
    if h1.ycor()>290:
        h1.sety(-290)
    if h1.ycor()<-290:
        h1.sety(290)
    

    #check collision with food
    if h1.distance(f1)<20:
        x=random.randint(-290,290)
        y=random.randint(-290,290)
        f1.goto(x,y)

        #increase the length of snake
        b1=turtle.Turtle()
        b1.speed(0)
        b1.penup()
        b1.shape("square")
        b1.color("red")
        bodies.append(b1)

        #increase score
        sc=sc+10
        if sc>hs:
            hs=sc
        sb.clear()
        sb.write("score:{} | Highest score:{}".format(sc,hs))
    
    #move snack bodies
    for i in range(len(bodies)-1,0,-1):
        x=bodies[i-1].xcor()
        y=bodies[i-1].ycor()
        bodies[i].goto(x,y)
    if len(bodies)>0:
        x=h1.xcor()
        y=h1.ycor()
        bodies[0].goto(x,y)
    move()
    #check collision with snack body
    for b in bodies:
        if b.distance(h1)<20:
            time.sleep(1)
            h1.goto(0,0)
            h1.direction="stop"
            for body in bodies:
                body.ht()
            bodies.clear()
            sc=0
            delay=0.1
            sb.clear()
            sb.write("score:{} | Highest score:{}".format(sc,hs))
    time.sleep(delay)
s1.mainloop()




