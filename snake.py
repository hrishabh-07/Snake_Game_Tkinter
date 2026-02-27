from turtle import *


MOVE_DISTANCE = 20
starting_position=[(0,0),(-20,0),(-40,0)]
UP=90
DOWN=270
LEFT=180
RIGHT=0
class Snake:

    def create_snake(self):
        for positon in starting_position:
            self.add_segment(positon)
    def add_segment(self, positon):
        new_segment = Turtle(shape="square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(positon)
        self.segments.append(new_segment)


    def __init__(self):
        self.segments = []
        self.screen = Screen()
        self.create_snake()
        self.head = self.segments[0]

    def move(self):
            for i in range(len(self.segments) - 1, 0, -1):
                # zero is not included, but since they all take each others position,
                # except for the 0th element as it's not involved,s
                # so we put a command outside the for loop that says the zeroth element to move forward or turn
                new_xcor = self.segments[i - 1].xcor()
                new_ycor = self.segments[i - 1].ycor()
                self.segments[i].goto(new_xcor, new_ycor)
            self.head.forward(MOVE_DISTANCE)

    def extend(self):
        # Add a new segment at the last segment's position
        self.add_segment(self.segments[-1].position())  # Start at the last segment's position
        # Add to the segment list
    def up(self):
        if self.head.heading() != DOWN:
           self.head.setheading(90)
    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(0)
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(180)
    def down(self):
        if self.head.heading() != UP:
             self.head.setheading(270)








