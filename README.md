# Number Guessing Game

A simple terminal number guessing game written in Python. It has three levels (Easy, Medium, Hard), and each player's progress is saved in a CSV file so they can continue from the same level next time.

## Features

- Three levels with different number ranges and scores
- Automatic registration for new players, starting at level 1
- Login for returning players, continuing from the level they reached
- Progress saved after every completed level
- Passwords stored as SHA-256 hashes
- No external dependencies

## Requirements

Python 3.8 or higher.

## Run

```bash
git clone https://github.com/ArmanEghbal-Zadeh/guess-the-number
cd REPO
python game.py
```

ArmanEghbal-Zadeh/guess-the-number

## How to play

1. Enter your username and password. If you are new, you are registered automatically.
2. Guess the number the game picked. It tells you "Higher!" or "Lower!".
3. A correct guess earns the level's score and moves you to the next level.
4. Type `q` at any time to quit; your progress stays saved.

## Files

| File | Description |
|------|-------------|
| `game.py` | Main game code |
| `levels.csv` | Level settings: `level, name, min, max, score` |
| `players.csv` | Player data: `username, password, level` (created and updated automatically) |

## Customizing levels

Edit `levels.csv` to change a range or score. You can also add new rows; the `level` numbers must be consecutive (1, 2, 3, 4, ...).

```csv
level,name,min,max,score
1,Easy,1,10,10
2,Medium,1,50,30
3,Hard,1,100,60
```

## Security note

This is a learning project. An unsalted SHA-256 hash is not enough for real-world systems. `players.csv` is listed in `.gitignore` so player data is not published.

## License

Released under the MIT License; see the `LICENSE` file for details.
