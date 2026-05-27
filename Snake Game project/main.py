from turtle import Turtle, Screen
from snake import Snake
from Food import food
from Scorecard import Scorecard
import time
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("orange")
screen.title("My Snake Game")
screen.tracer(0)
snake = Snake()
food = food()
scores = Scorecard()



screen.listen()

screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")
game_over = False
while game_over == False:
    screen.update()
    time.sleep(0.1)
    snake.move()
    if snake.head.xcor() > 290 or snake.head.ycor() > 290 or snake.head.ycor() < -290 or snake.head.xcor() < -290:
        game_over = True
        scores.game_over()     
       
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        scores.increase_scorecard()

    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            game_over = True
            scores.game_over()
            
           
screen.mainloop()