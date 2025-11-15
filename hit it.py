from turtle import *
class Sprite(Turtle):
    def __init__(self,x,y,shape="circle",step=10,color="red",heading=0):
        super().__init__()
        self.penup()
        self.goto(x,y)
        self.color(color)
        self.step=step
        self.shape(shape)
        self.points=0
        self.setheading(heading)

    def right(self):
        self.goto(self.xcor() + self.step, self.ycor())
    def left(self):
        self.goto(self.xcor() - self.step, self.ycor())
    def up(self):
        self.goto(self.xcor(), self.ycor() + self.step)
    def down(self):
        self.goto(self.xcor(), self.ycor() - self.step)
    def is_collide(self,sprite):
        dist=self.distance(sprite.xcor(),sprite.ycor())
        if dist<30:
            return True
        else:
            return False
    def set_move(self,x_start,y_start,x_end,y_end):
        self.x_start=x_start
        self.x_end=x_end
        self.y_start=y_start
        self.y_end=y_end
        self.goto(x_start,y_start)
        self.setheading(self.towards(x_end,y_end))
    def make_step(self):
        self.forward(self.step)
        if self.distance(self.x_end,self.y_end)<self.step:
            self.set_move(self.x_end,self.y_end,self.x_start,self.y_start)
width=250
kvadrant0=Sprite(width,-150, "square",color="blue")
kvadrant0.set_move(width,-150,-width,-150)
kvadrant1=Sprite(0,0, "square",color="blue")
kvadrant1.set_move(-width,-75,width,-75)
kvadrant2=Sprite(-width,150, "square",color="blue")
kvadrant2.set_move(width,0,-width,0)
kvadrant3=Sprite(125,75, "square",color="blue")
kvadrant3.set_move(-width,75,width,75)
kvadrant4=Sprite(-125,-75, "square",color="blue")
kvadrant4.set_move(width,150,-width,150)
player=Sprite(0,-250,"turtle",heading=90)
kvadrantsi=[
    kvadrant0,
    kvadrant1,
    kvadrant2,
    kvadrant3,
    kvadrant4
]
goal=Sprite(0,300,"triangle",color="green")
scr=player.getscreen()
scr.listen()
scr.onkey(player.up,"Up")
scr.onkey(player.right,"Right")
scr.onkey(player.left,"Left")
scr.onkey(player.down,"Down")

while player.points < 3 :
    for enemy in kvadrantsi:
        enemy.make_step()
        if player.xcor() > width - 50:
            player.goto(width - 50, player.ycor())
        if player.xcor() < -width + 50:
            player.goto(-width + 50, player.ycor())
    if player.is_collide(goal):
        player.points+=1
        player.goto(0,-250)
    if player.is_collide(kvadrant0) or player.is_collide(kvadrant1) or player.is_collide(kvadrant2) or player.is_collide(kvadrant3) or player.is_collide(kvadrant4) :
        player.points-=1
        player.goto(0,-250)
    if player.points < 0:
        break