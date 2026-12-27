"""Colours, fonts and small drawing helpers shared by main.py and answer.py.

The map image is a fixed asset, so the palette is built around it: the canvas
uses the map's own ocean blue, which makes the image blend into the window
instead of sitting in a visible rectangle.
"""

import tkinter.font

# Sampled from blank_states_img.gif so the map's edge disappears into the window.
OCEAN = "#B3E2EE"
INK = "#0B2A38"
MUTED = "#42717F"
TRACK = "#7FB4C6"
PAPER = "#FBF6EA"
CORRECT = "#0F6B3F"
WRONG = "#B3402F"
WARN = "#9A6A12"
ACCENT = "#B4531F"
LEADER = "#5E8A99"

_SANS = ("Inter", "Segoe UI", "Helvetica Neue", "Avenir Next", "Helvetica",
         "DejaVu Sans", "Liberation Sans", "Arial")
_MONO = ("JetBrains Mono", "SF Mono", "Consolas", "Menlo",
         "DejaVu Sans Mono", "Liberation Mono", "Courier New")

_available = None
_fonts = {}


def _families():
    global _available
    if _available is None:
        try:
            _available = set(tkinter.font.families())
        except Exception:
            _available = set()
    return _available


def family(preferred):
    """First installed family from a preference list, else Tk's default."""
    fams = _families()
    for name in preferred:
        if name in fams:
            return name
    return "Helvetica"


def sans(size, weight="normal"):
    return (family(_SANS), size, weight)


def mono(size, weight="normal"):
    return (family(_MONO), size, weight)


def measure(text, font):
    """Pixel width of text in a turtle font tuple, for placing a caret."""
    key = font
    f = _fonts.get(key)
    if f is None:
        fam, size, weight = font
        f = tkinter.font.Font(family=fam, size=size, weight=weight)
        _fonts[key] = f
    return f.measure(text)


def text(pen, x, y, message, font, color, anchor="center"):
    align = {"w": "left", "e": "right"}.get(anchor, anchor)
    pen.penup()
    pen.goto(x, y)
    pen.color(color)
    pen.write(message, align=align, font=font)


def leader(pen, x0, y0, x1, y1, color, gap=24):
    """Hairline from a state's point towards its label, stopping short of it."""
    dx, dy = x1 - x0, y1 - y0
    dist = (dx * dx + dy * dy) ** 0.5
    if dist <= gap:
        return
    stop = (dist - gap) / dist
    pen.penup()
    pen.goto(x0, y0)
    pen.dot(2, color)
    pen.color(color)
    pen.pensize(1)
    pen.pendown()
    pen.goto(x0 + dx * stop, y0 + dy * stop)
    pen.penup()


def rule(pen, x1, x2, y, color, width=1):
    pen.penup()
    pen.goto(x1, y)
    pen.color(color)
    pen.pensize(width)
    pen.pendown()
    pen.goto(x2, y)
    pen.penup()
    pen.pensize(1)


def panel(pen, x, y, w, h, r, fill=None, outline=None, width=1):
    """Rounded rectangle centred on (x, y), optionally filled and stroked."""
    left, right = x - w / 2.0, x + w / 2.0
    bottom, top = y - h / 2.0, y + h / 2.0
    r = min(r, w / 2.0, h / 2.0)

    pen.penup()
    pen.goto(left + r, bottom)
    pen.setheading(0)
    pen.color(outline or fill or INK)
    pen.pensize(width)
    pen.pendown()
    if fill:
        pen.fillcolor(fill)
        pen.begin_fill()
    for run, turn in ((w - 2 * r, 90), (h - 2 * r, 90),
                      (w - 2 * r, 90), (h - 2 * r, 90)):
        pen.forward(run)
        pen.circle(r, turn)
    if fill:
        pen.end_fill()
    pen.penup()
    pen.pensize(1)
