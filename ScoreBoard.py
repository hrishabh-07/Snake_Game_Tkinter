from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.pencolor('white')
        self.penup()
        self.hideturtle()
        self.goto(0, 250)
        self.update_scoreboard()  # Properly initialize the score display

    def update_scoreboard(self):
        self.clear()  # Clears the previous score
        self.write(f"Score: {self.score}", align="center", font=("Courier", 20, "normal"))
    def game_over(self):
        self.update_scoreboard()
        self.goto(0, 0)
        self.write("Game Over", align="center", font=("Courier", 20, "normal"))
