from turtle import Turtle
ALIGN = "center"
FONT_SCORE = ('Courier', 15, 'normal')
FONT_GAMEOVER = ('Courier', 30, 'normal')

class Score(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.goto(x=0, y=280)
        self.hideturtle()
        self.current_score = 0
        self.high_score = 0
        self.show_scoreboard()

    def show_scoreboard(self):
        self.clear()
        self.write(f"Current score: {self.current_score}  High score: {self.high_score} ", align=ALIGN, font=FONT_SCORE)

    def increase_score(self):
        self.current_score += 1
        self.show_scoreboard()

    def reset(self):
        if self.current_score > self.high_score:
            self.high_score = self.current_score
            
        self.current_score = 0
        self.show_scoreboard()
        

