from turtle import Turtle, Screen
from random import randint as rnd
from snake import Snake
from food import Food
from scoreboard import ScoreBoard
import time

sc = Screen()
h = "head.gif"
b = "body.gif"
f = "f.gif"
sc.addshape(f)
sc.addshape(h)
sc.addshape(b)
############
snake = Snake(b, h)
food = Food()
score = ScoreBoard()
##########


food.shape(f)


sc.bgcolor("black")
sc.setup(600, 600)
sc.tracer(0)

sc.listen()
sc.onkey(snake.up, "Up")
sc.onkey(snake.down, "Down")
sc.onkey(snake.left, "Left")
sc.onkey(snake.right, "Right")
while True:
    sc.update()
    time.sleep(0.1)
    if snake.head.distance(food) < 15:
        food.new()
        score.score += 1
        score.new()
        snake.long_snake()

    if not snake.active():
        score.game_over()
        score.save_score()
        break

    snake.move()


sc.mainloop()
