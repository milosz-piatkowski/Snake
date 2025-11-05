from turtle import Turtle
import random

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("purple")
        self.penup()
        self.shapesize(0.5,0.5)
        self.refersh()

    def refersh(self):
        self.teleport(random.randint(-280,280),random.randint(-280,280))