from turtle import Turtle

UP = 90
DOWN = 270
RIGHT = 0
LEFT = 180


class Snake:
    def __init__(self, b, h):
        self.body = []
        self.lenght = 3
        self.bshape = b
        self.hshape = h
        self.head = self.creat_head()
        self.create_snake()
        self.head.shape(self.bshape)
        self.tail = self.body[self.lenght - 1]
        self.step = 10

    def creat_head(self):
        h = Turtle()
        h.shape(self.hshape)
        h.penup()
        self.body.append(h)
        return h

    def create_snake(self):
        for i in range(1, self.lenght):
            self.add_part((-(i * 20), 0))

    def add_part(self, pos):
        new = Turtle()
        new.shape(self.bshape)
        # new.color("white")
        new.penup()
        new.goto(pos)
        self.body.append(new)

    def extend(self):
        self.add_part(self.tail.position())
        self.lenght += 1

    def long_snake(self):
        new = Turtle()
        new.shape(self.bshape)
        new.penup()
        new.goto(self.tail.position())
        self.body.append(new)
        self.tail = new
        self.lenght += 1

    def move(self):
        for i in range(self.lenght - 1, 0, -1):
            self.body[i].goto(self.body[i - 1].position())
        self.head.forward(self.step)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def active(self):
        if abs(self.head.xcor()) > 280 or abs(self.head.ycor()) > 280:
            return False
        for seg in self.body[1:]:
            if self.head.distance(seg) < 7:
                return False
        return True
