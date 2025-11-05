from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time
screen = Screen()
screen.setup(width=600,height=600)
screen.bgcolor("lightgreen")
screen.title("Snake game")
screen.listen()
screen.tracer(0)

snake = Snake()
screen.onkey(snake.turn_left, "Left")
screen.onkey(snake.turn_right, "Right")
screen.onkey(snake.move_with_w, "Up")
screen.onkey(snake.move_with_s, "Down")
zycie = True
food = Food()
scoreboard = Scoreboard()
while zycie:
    screen.update()
    time.sleep(0.05)

    snake.move()

    if snake.head.distance(food) < 15:
        food.refersh()
        snake.snake_ate()
        scoreboard.adding_score()

    if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 290 or snake.head.ycor() < -290:
        zycie = False
        scoreboard.game_over()

    for snake_parts in snake.wonsz[1:]:
        if snake.head.distance(snake_parts) < 10:
            zycie = False
            scoreboard.game_over()



screen.exitonclick()


