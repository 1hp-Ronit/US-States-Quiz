from turtle import Turtle

import pandas

import theme

data = pandas.read_csv("50_states.csv")
STATES = list(data.state)

LABEL_FONT = theme.sans(9, "bold")


class Answer(Turtle):
    """One guess: checks it against the CSV and writes it onto the map."""

    def __init__(self, guessed_state):
        super().__init__(visible=False)
        self.guessed_state = guessed_state
        self.x_cor = 0
        self.y_cor = 0

    def is_correct(self):
        return self.guessed_state in STATES

    def write_state(self):
        if not self.is_correct():
            return
        row = data[data.state == self.guessed_state].iloc[0]
        self.x_cor = int(row.x)
        self.y_cor = int(row.y)
        theme.text(self, self.x_cor, self.y_cor, self.guessed_state,
                   LABEL_FONT, theme.INK)
