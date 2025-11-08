from turtle import Turtle, Screen
RUCH = 20
screen= Screen()
STARTING_POSITION = [(0,0),(-20,0),(-40,0)]
class Snake:

    def __init__(self):
        self.wonsz = []
        self.create_snake()
        self.head = self.wonsz[0]

    def create_snake(self):
        for position in STARTING_POSITION:
            self.add_segment(position)

    def add_segment(self,position):
        snake = Turtle("square")
        snake.color("red")
        snake.penup()
        snake.goto(position)
        self.wonsz.append(snake)

    def snake_ate(self):
        self.add_segment(self.wonsz[-1].position())

    def turn_left(self):
        #self.head.setheading(90)
        if self.wonsz[0].heading() == 90:
            self.wonsz[0].left(90)
        elif self.wonsz[0].heading() == 270:
            self.wonsz[0].right(90)

    def move_with_w(self):
        #self.head.setheading(90)
        if self.wonsz[0].heading() == 0:
            self.wonsz[0].left(90)
        elif self.wonsz[0].heading() == 180:
            self.wonsz[0].right(90)

    def move_with_s(self):
        #self.head.setheading(270)
        if self.wonsz[0].heading() == 0:
            self.wonsz[0].right(90)
        elif self.wonsz[0].heading() == 180:
            self.wonsz[0].left(90)


    def turn_right(self):
        #self.head.setheading(0)
        if self.wonsz[0].heading() == 90:
            self.wonsz[0].right(90)
        elif self.wonsz[0].heading() == 270:
            self.wonsz[0].left(90)

    def move(self):
        for numer_weza in range(len(self.wonsz) - 1, 0, -1):
            new_x = self.wonsz[numer_weza - 1].xcor()
            new_y = self.wonsz[numer_weza - 1].ycor()
            self.wonsz[numer_weza].goto(new_x, new_y)
        self.wonsz[0].forward(RUCH)

    def reset(self):
        for segments in self.wonsz:
            segments.goto(x=1000,y=1000)
        self.wonsz.clear()
        self.create_snake()
        self.head = self.wonsz[0]