import turtle
from answer import Answer

screen = turtle.Screen()
image = "blank_states_img.gif"
screen.addshape(image)
screen.title("U.S. States game")
turtle.shape(image)

# def get_cor(x,y):
#     print(x,y)
# screen.onscreenclick(get_cor)

score = 0
guessed_states = []
while score < 51:
    answer_state = screen.textinput(title=f"Current Score is {score}/50", prompt="What's another state name?").title()
    answer = Answer(answer_state)
    answer.write_state()
    # Increment Score
    if answer.is_correct() and answer_state not in guessed_states:
        guessed_states.append(answer_state)
        score += 1
answer.game_finished()
turtle.mainloop()
