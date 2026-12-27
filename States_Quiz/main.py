"""US States Quiz - type all 50 state names and they appear on the map.

The screen chrome, the score display and the keyboard input all live here;
answer.py checks each guess and writes it onto the map.
"""

import turtle

import theme
from answer import STATES, Answer

WIDTH, HEIGHT = 880, 680
TITLE = "US States Quiz"

# Header and footer sit above and below the 725x491 map, which stays centred.
HEADER_LEFT = -400
HEADER_RIGHT = 400
PROGRESS_Y = 286
FEEDBACK_Y = -270
FIELD_Y = -296
FIELD_W, FIELD_H = 400, 40

FEEDBACK = {
    "correct": (theme.CORRECT, "✓ {}"),
    "repeat": (theme.WARN, "Already found — {}"),
    "wrong": (theme.WRONG, "✗ Not a US state"),
    "empty": (theme.MUTED, "Type a state name first"),
}

CARD_W, CARD_H = 560, 300
END_W, END_H = 640, 72


class Game:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.title(TITLE)
        self.screen.setup(WIDTH, HEIGHT)
        self.screen.bgcolor(theme.OCEAN)
        self.screen.tracer(0)
        self.screen.addshape("blank_states_img.gif")

        self.map = turtle.Turtle(shape="blank_states_img.gif")
        self.map.penup()
        self.map.goto(0, 0)

        self.chrome = self._pen()
        self.hud = self._pen()
        self.field = self._pen()
        self.card = self._pen()

        self.phase = "intro"
        self.score = 0
        self.misses = 0
        self.guesses = 0
        self.guessed = []
        self.buffer = ""
        self.feedback = None
        self.caret_on = True

        self._draw_chrome()
        self._draw_hud()
        self._draw_field()
        self._draw_start_card()

        # turtle's onkeypress drops the event object, so bind the canvas
        # directly: the handler needs event.char to know what was typed.
        canvas = self.screen.getcanvas()
        canvas.bind("<KeyPress>", self.on_key)
        self.screen.onclick(self.on_click)
        self.screen.listen()
        canvas.focus_force()
        self.screen.update()
        self._blink()

    # -- turtles ---------------------------------------------------------
    def _pen(self):
        pen = turtle.Turtle(visible=False)
        pen.penup()
        return pen

    # -- chrome ----------------------------------------------------------
    def _draw_chrome(self):
        pen = self.chrome
        theme.text(pen, HEADER_LEFT, 308, "US STATES QUIZ",
                   theme.sans(17, "bold"), theme.INK, "w")
        theme.text(pen, HEADER_LEFT, 268, "50 STATES",
                   theme.mono(8), theme.MUTED, "w")
        theme.text(pen, HEADER_RIGHT, 268, "MISSES 0",
                   theme.mono(8), theme.MUTED, "e")
        theme.rule(pen, HEADER_LEFT, HEADER_RIGHT, PROGRESS_Y, theme.TRACK, 2)
        theme.text(pen, HEADER_RIGHT, FIELD_Y, "ESC QUITS",
                   theme.mono(8), theme.MUTED, "e")

    def _draw_hud(self):
        pen = self.hud
        pen.clear()
        theme.text(pen, HEADER_RIGHT, 308, "{} / 50".format(self.score),
                   theme.sans(17, "bold"), theme.INK, "e")
        theme.text(pen, HEADER_RIGHT, 268, "MISSES {}".format(self.misses),
                   theme.mono(8), theme.MUTED, "e")
        if self.score:
            theme.rule(pen, HEADER_LEFT,
                       HEADER_LEFT + (HEADER_RIGHT - HEADER_LEFT) * self.score / 50.0,
                       PROGRESS_Y, theme.INK, 2)
        if self.feedback:
            color, template = FEEDBACK[self.feedback[0]]
            theme.text(pen, 0, FEEDBACK_Y, template.format(*self.feedback[1:]),
                       theme.sans(12, "bold"), color)
        self.screen.update()

    def _draw_field(self):
        pen = self.field
        pen.clear()
        if self.phase == "done":
            self.screen.update()
            return
        theme.panel(pen, 0, FIELD_Y, FIELD_W, FIELD_H, FIELD_H / 2.0,
                    fill=theme.PAPER, outline=theme.INK, width=1)
        if self.buffer:
            font = theme.sans(17, "bold")
            theme.text(pen, 0, FIELD_Y, self.buffer, font, theme.INK)
            if self.caret_on:
                edge = theme.measure(self.buffer, font) / 2.0
                pen.penup()
                pen.goto(edge + 4, FIELD_Y - 10)
                pen.color(theme.ACCENT)
                pen.pensize(2)
                pen.pendown()
                pen.goto(edge + 4, FIELD_Y + 10)
                pen.penup()
                pen.pensize(1)
        else:
            theme.text(pen, 0, FIELD_Y, "Type a state name",
                       theme.sans(15), theme.MUTED)
        self.screen.update()

    # -- cards -----------------------------------------------------------
    def _card_shell(self):
        pen = self.card
        pen.clear()
        theme.panel(pen, 0, 10, CARD_W, CARD_H, 22,
                    fill=theme.PAPER, outline=theme.INK, width=1)

    def _draw_start_card(self):
        self._card_shell()
        pen = self.card
        theme.text(pen, 0, 82, "US STATES QUIZ", theme.sans(32, "bold"), theme.INK)
        theme.rule(pen, -70, 70, 50, theme.INK, 1)
        theme.text(pen, 0, 16, "Type a state name and press Enter.",
                   theme.sans(14), theme.INK)
        theme.text(pen, 0, -14, "50 states. Spelling counts.",
                   theme.sans(11), theme.MUTED)
        theme.text(pen, 0, -66, "PRESS ENTER TO BEGIN",
                   theme.mono(10, "bold"), theme.ACCENT)
        self.screen.update()

    def _draw_end_bar(self):
        """The ending sits in the footer, so the finished map stays visible."""
        pen = self.card
        pen.clear()
        theme.panel(pen, 0, FIELD_Y, END_W, END_H, 16,
                    fill=theme.PAPER, outline=theme.INK, width=1)
        guesses = "guess" if self.guesses == 1 else "guesses"
        misses = "miss" if self.misses == 1 else "misses"
        theme.text(pen, -END_W / 2.0 + 26, FIELD_Y, "ALL 50 STATES",
                   theme.sans(14, "bold"), theme.INK, "w")
        theme.text(pen, 0, FIELD_Y,
                   "Found in {} {} · {} {}".format(self.guesses, guesses,
                                                   self.misses, misses),
                   theme.sans(11), theme.MUTED)
        theme.text(pen, END_W / 2.0 - 26, FIELD_Y, "PRESS ESC TO CLOSE",
                   theme.mono(9, "bold"), theme.ACCENT, "e")
        self.screen.update()

    # -- input -----------------------------------------------------------
    def on_key(self, event):
        key = event.keysym
        char = event.char if len(event.char) == 1 else ""
        if not char and len(key) == 1:
            char = key
        printable = len(char) == 1 and (char.isalpha() or char in " -'.")

        if self.phase == "intro":
            if printable:
                self.begin()
                self._append(char)
            elif key in ("Return", "KP_Enter", "space"):
                self.begin()
            elif key == "Escape":
                self.quit()
            return
        if self.phase == "done":
            if key in ("Escape", "Return", "KP_Enter"):
                self.quit()
            return
        if key in ("Return", "KP_Enter"):
            self.submit()
        elif key == "BackSpace":
            self.buffer = self.buffer[:-1]
            self._draw_field()
        elif key == "Escape":
            self.quit()
        elif printable:
            self._append(char)

    def on_click(self, x, y):
        if self.phase == "intro":
            self.begin()
        elif self.phase == "done":
            self.quit()

    def _append(self, char):
        if len(self.buffer) >= 24:
            return
        if not self.buffer and self.feedback:
            self.feedback = None
            self._draw_hud()
        self.buffer += char
        self.caret_on = True
        self._draw_field()

    def begin(self):
        self.phase = "playing"
        self.card.clear()
        self._draw_hud()
        self._draw_field()

    def submit(self):
        name = " ".join(self.buffer.split()).title()
        self.buffer = ""
        if not name:
            self.feedback = ("empty",)
            self._draw_hud()
            self._draw_field()
            return

        self.guesses += 1
        if name in STATES:
            if name in self.guessed:
                self.feedback = ("repeat", name)
            else:
                self.guessed.append(name)
                self.score += 1
                Answer(name).write_state()
                self.feedback = ("correct", name)
        else:
            self.misses += 1
            self.feedback = ("wrong",)

        self._draw_hud()
        self._draw_field()
        if self.score == 50:
            self.finish()

    def finish(self):
        self.phase = "done"
        self.feedback = None
        self._draw_hud()
        self._draw_field()
        self._draw_end_bar()

    def quit(self):
        self.screen.bye()

    # -- caret -----------------------------------------------------------
    def _blink(self):
        if self.phase == "playing":
            self.caret_on = not self.caret_on
            self._draw_field()
        self.screen.ontimer(self._blink, 550)

    def run(self):
        self.screen.mainloop()


if __name__ == "__main__":
    Game().run()
