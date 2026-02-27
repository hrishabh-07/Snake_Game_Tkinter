from turtle import Screen
from food import Food
from snake import *
import time
from ScoreBoard import Scoreboard
screen=Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)
snake = Snake()
food = Food()
scoreboard = Scoreboard()
screen.listen()
game_is_on = True
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")
while game_is_on:
    snake.move()
    screen.update()
    time.sleep(0.09)

    if snake.head.distance(food) < 15:
        scoreboard.score += 1
        scoreboard.update_scoreboard()
        snake.extend()
        food.refresh()
    if snake.head.xcor() > 380 or snake.head.xcor() < -380 or snake.head.ycor() > 280 or snake.head.ycor()<-280:
        scoreboard.game_over()
        game_is_on = False
    for segment in snake.segments[1:]:
       if segment.distance(snake.head) < 10:
            scoreboard.game_over()
            game_is_on = False









screen.exitonclick()