from turtle import *
import random
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_wid=0.5, stretch_len=0.5)
        self.color("blue")
        self.speed(3)
        self.screen=Screen()
        self.screen.bgcolor("black")
    def refresh(self):
        random_x = random.randint(-190, 190)
        random_y = random.randint(-140, 140, )
        self.goto(random_x, random_y)
        # We don't put this in the constructor, because in the main file, when the while loop runs
        #and if we put Food() in the loop then each time the loop runs,
        # a new turtle segment is created, without the removal of the previous food(turtle)
