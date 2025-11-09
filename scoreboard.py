from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        with open("high_score.txt", mode='r') as file:
            self.high_score = int(file.read())
        self.ht()
        self.teleport(0,260)
        self.write(f"Score:{self.score}   Highest Score:{self.high_score}",move=False,align="center",font=("Arial",20,"normal"))

    def adding_score(self):
        self.score +=1
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score}   Highest Score: {self.high_score}", move=False, align="center", font=("Arial", 20, "normal"))

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("high_score.txt", mode='w') as file:
                file.write(str(self.high_score))
        self.score = 0
        self.update_scoreboard()

    def game_over(self):
        self.teleport(0, 0)
        self.write("Game Over", move=False,align="center",font=("ArialBlack",40,"normal"))

