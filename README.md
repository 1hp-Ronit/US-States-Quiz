# US States Quiz

Type US state names and each one is written on a blank map where it belongs. The state list, and the coordinates for each label, come from `50_states.csv`.

```bash
cd States_Quiz
python3 main.py
```

| File | Role |
| --- | --- |
| `main.py` | the turtle screen and the input loop |
| `answer.py` | the `Answer` turtle: checks a guess against the CSV, writes it at the state's x/y, prints the closing message |
| `blank_states_img.gif` | the map |
| `50_states.csv` | state names with x/y label positions |

Needs `pandas` and Tkinter. Run it from `States_Quiz/`, since the map is loaded by relative path.

Two things to know before playing: the loop condition is `score < 51`, so after all 50 states it keeps asking for another name - close the window when you are done. And guesses are matched exactly after `.title()`, so spelling counts.
