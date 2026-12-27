from turtle import Turtle

import pandas

import theme

data = pandas.read_csv("50_states.csv")
STATES = list(data.state)

LABEL_FONT = theme.sans(9, "bold")
LABEL_HEIGHT = 15  # one line of 9pt bold, used when checking for collisions

# The northeast corner is too small for its own names: centred on their state
# they overlap each other, so these are moved out by hand into the Atlantic,
# each with a leader line back to its state. Offsets are map pixels, measured
# from the state's point.
NUDGED = {
    "Vermont": (-32, 4),
    "New Hampshire": (66, 1),
    "Massachusetts": (56, -4),
    "Rhode Island": (50, -6),
    "Connecticut": (71, -28),
    "Maryland": (0, -7),
}
LEADER_MIN = 14  # only draw a leader when the label has really moved

# Everything else starts on its state's point and is nudged a few pixels if
# that would collide with a label already placed. Small, in order of distance.
NUDGES = [(0, 0)] + [(dx, dy)
                     for r in (10, 16, 24, 32)
                     for dx, dy in ((0, r), (0, -r), (r, 0), (-r, 0),
                                    (r, r), (-r, r), (r, -r), (-r, -r))]

POINTS = {row.state: (int(row.x), int(row.y)) for _, row in data.iterrows()}

_layout = None


def _box(name, x, y):
    half = theme.measure(name, LABEL_FONT) / 2.0
    return (x - half, y - LABEL_HEIGHT / 2.0,
            x + half, y + LABEL_HEIGHT / 2.0)


def _hits(box, boxes):
    for other in boxes:
        if not (box[2] <= other[0] or other[2] <= box[0]
                or box[3] <= other[1] or other[3] <= box[1]):
            return True
    return False


def _compute_layout():
    """Where each name sits. Worked out once, so it never depends on the
    order the states are guessed in."""
    boxes = []
    placed = {}
    for name, (dx, dy) in NUDGED.items():
        x, y = POINTS[name]
        placed[name] = (dx, dy)
        boxes.append(_box(name, x + dx, y + dy))

    for name, (x, y) in POINTS.items():
        if name in placed:
            continue
        for dx, dy in NUDGES:
            if abs(x + dx) > 392 or abs(y + dy) > 275:
                continue
            box = _box(name, x + dx, y + dy)
            if not _hits(box, boxes):
                placed[name] = (dx, dy)
                boxes.append(box)
                break
        else:  # nothing free nearby: leave it on the state and accept it
            placed[name] = (0, 0)
            boxes.append(_box(name, x, y))
    return placed


def layout():
    global _layout
    if _layout is None:
        _layout = _compute_layout()
    return _layout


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
        self.x_cor, self.y_cor = POINTS[self.guessed_state]
        dx, dy = layout()[self.guessed_state]
        if (dx * dx + dy * dy) ** 0.5 >= LEADER_MIN:
            theme.leader(self, self.x_cor, self.y_cor,
                         self.x_cor + dx, self.y_cor + dy, theme.LEADER)
        theme.text(self, self.x_cor + dx, self.y_cor + dy, self.guessed_state,
                   LABEL_FONT, theme.INK)
