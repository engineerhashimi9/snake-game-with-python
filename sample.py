from turtle import Turtle, Screen
from random import randint as rnd

angles = [0, 90, 180, 270]
sc = Screen()
sc.bgcolor("black")
sc.setup(600, 600)
snake = Turtle("square")
snake.color("white")
snake1 = Turtle("square")
snake1.color("white")
snake2 = Turtle("square")
snake2.color("white")
snake.penup()
snake2.penup()
snake1.penup()
snake1.goto(-20, 0)
snake2.goto(-40, 0)
# r = snake.stamp()
# snake.write("Hello world !", True, "center", ("Arial", 20, "normal"))
score = Turtle()
s = 0
score.color("white")
score.hideturtle()
score.penup()
score.goto(-30, 270)
score.write(f"Score : {s}", True, "center", ("Arial", 15, "normal"))
####################
fruit = Turtle()
fruit.color("red")
fruit.hideturtle()
fruit.penup()
fruit.speed("fastest")
fruit.goto(rnd(-270, 270), rnd(-270, 270))
fruit.dot(20, "red")

s = 1
while True:
    if snake.xcor() > 300:
        snake.teleport(-300, snake.ycor())
    if snake.xcor() < -300:
        snake.teleport(300, snake.ycor())
    if snake.ycor() > 300:
        snake.teleport(snake.xcor(), -300)
    if snake.ycor() < -300:
        snake.teleport(snake.xcor(), 300)
    sc.listen()
    sc.onkey(
        lambda: (
            snake.setheading(180)
            if snake.heading() in (90, 270)
            else snake.setheading(snake.heading())
        ),
        "Left",
    )
    sc.onkey(
        lambda: (
            snake.setheading(0)
            if snake.heading() in (90, 270)
            else snake.setheading(snake.heading())
        ),
        "Right",
    )
    sc.onkey(
        lambda: (
            snake.setheading(90)
            if snake.heading() in (0, 180)
            else snake.setheading(snake.heading())
        ),
        "Up",
    )
    sc.onkey(
        lambda: (
            snake.setheading(270)
            if snake.heading() in (0, 180)
            else snake.setheading(snake.heading())
        ),
        "Down",
    )
    s += 1
    # score.write(f"Score : {s}", True, "center", ("Arial", 15, "normal"))

    if snake.position() == fruit.position():
        fruit.undo()

        fruit.goto(rnd(-270, 270), rnd(-270, 270))
        fruit.dot(20, "red")
    sc.title("Snake🐛")
    snake2.forward(20)
    snake1.forward(20)
    snake.forward(20)


sc.mainloop()
