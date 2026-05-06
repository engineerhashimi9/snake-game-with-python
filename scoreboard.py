from turtle import Turtle

ALI = "center"
FONT = ("Arial", 15, "normal")


class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.color("orange")
        self.score = 0
        self.get_highscore()
        self.new()
        self.show_highscore()

    def new(self):
        self.clear()
        self.show_highscore()
        self.goto(-30, 270)
        self.write(f"Score : {self.score}", False, ALI, FONT)

    def show_highscore(self):
        self.goto(200, 270)
        self.write(f"High score : {self.high_score}", False, ALI, FONT)

    def game_over(self):
        self.home()
        self.write("GAME OVER!", False, ALI, FONT)

    def save_score(self):
        if self.score > self.high_score:
            with open("scores.txt", "w") as score:
                score.write(str(self.score))
            self.high_score = score

    def get_highscore(self):
        with open("scores.txt", "r") as score:
            self.high_score = int(score.read())
