from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Score
import time

def initialize_game():
    global snake, food, score, screen, delay, game_is_on

    # ---- Screen setup ----
    screen = Screen()
    screen.setup(width=600, height=600)
    screen.bgcolor("black")
    screen.title("Snake Game - Simor")
    screen.tracer(0)

    game_is_on = True

    level_choice = screen.textinput(
        title="Choose the difficulty level",
        prompt='Type: "e" for easy, "h" for hard or "v" for veteran'
    )


    if level_choice and level_choice.lower() == "h":
        delay = 70
    elif level_choice and level_choice.lower() == "v":
        delay = 50
    else:
        delay = 90

    snake = Snake()
    food = Food()
    score = Score()

    screen.listen()
    screen.onkey(snake.up, "Up")
    screen.onkey(snake.down, "Down")
    screen.onkey(snake.left, "Left")
    screen.onkey(snake.right, "Right")


initialize_game()
while game_is_on:
    
    screen.update()
    screen.ontimer(snake.move(), delay)

    # Collision with food
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        score.increase_score()

    # Collision with wall
    if (
        snake.head.xcor() > 290 or snake.head.xcor() < -300 or
        snake.head.ycor() > 300 or snake.head.ycor() < -290
    ):
        score.reset()
        snake.reset()
        if score.current_score == score.high_score:
            screen.textinput(
                title="What is you name?",
                prompt='Type your name'
            )


    # Collision with tail
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            score.reset()
            snake.reset()


screen.exitonclick()
