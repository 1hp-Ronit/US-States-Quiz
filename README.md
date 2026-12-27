# US States Quiz

Type US state names and each one is written on a blank map where it belongs. The state list, and the coordinates for each label, come from `50_states.csv`.

```bash
cd States_Quiz
python3 main.py
```

The opening card explains the game; type a state name and press Enter, or just start typing. The header tracks your score, misses and progress, the footer tells you whether a guess landed, and the game ends with a summary once all 50 states are on the map. Esc quits at any point.

| File | Role |
| --- | --- |
| `main.py` | the turtle screen, the header and footer, and the keyboard input |
| `answer.py` | the `Answer` turtle: checks a guess against the CSV, writes it at the state's x/y |
| `theme.py` | the palette, font choice and the drawing helpers both files use |
| `blank_states_img.gif` | the map |
| `50_states.csv` | state names with x/y label positions |

Needs `pandas` and Tkinter. Run it from `States_Quiz/`, since the map is loaded by relative path.

Guesses are matched exactly after `.title()`, so spelling counts: `new york` works, `newyork` does not.
