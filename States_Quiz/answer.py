from turtle import Turtle
import pandas

data = pandas.read_csv("50_states.csv")
STATES = list(data.state)


class Answer(Turtle):
    def __init__(self, guessed_state):
        super().__init__()
        self.guessed_state = guessed_state
        self.x_cor = 0
        self.y_cor = 0
        self.hideturtle()

    def is_correct(self):
        if self.guessed_state in STATES:
            return True
        return False

    def write_state(self):
        if self.is_correct():
            self.x_cor = int(data.x[data.state == self.guessed_state].iloc[0])
            self.y_cor = int(data.y[data.state == self.guessed_state].iloc[0])
            self.penup()
            self.goto(x=self.x_cor, y=self.y_cor)
            self.write(self.guessed_state, align="center", font=("Times", 10, "bold"))

    def game_finished(self):
        self.penup()
        self.goto(x=0, y=230)
        self.write("Yayyy! You've finished the challenge", align="center", font=("Times", 30, "bold"))
