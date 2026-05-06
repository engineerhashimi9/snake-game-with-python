from turtle import Turtle
from random import randint as rnd


class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.shapesize(0.8, 0.8)
        self.color("red")
        self.speed("fastest")
        self.new()

    def new(self):
        self.goto(rnd(-270, 270), rnd(-270, 270))
