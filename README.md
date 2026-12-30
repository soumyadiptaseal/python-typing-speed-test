# Python Typing Speed Test

A beginner-friendly typing speed test application built using Python. It displays a randomly selected sentence, measures typing time, calculates typing speed and accuracy, and tracks the user's personal best score.

## Features

- Random sentence selection using the `random` module.
- Measures typing time using the `time` module.
- Calculates typing speed in Words Per Minute (WPM).
- Calculates typing accuracy as a percentage.
- Counts matching characters and typing mistakes.
- Tracks and saves the highest WPM score.
- Retains the personal best score between program runs using a text file.

## Requirements

- Python 3.9 or newer.
- No external libraries required.

## Project Structure

```text
python-starter/
│
├── typing_test.py
├── best_score.txt
├── README.md
└── .gitignore
```

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python typing_test.py
```

5. Type the displayed sentence and view your results.

**Note:** The `best_score.txt` file should initially contain `0`. The program updates it whenever you achieve a new personal best.

## Concepts Learned

Through this project, I practised:

- Variables and data types.
- Lists and strings.
- `random.choice()`.
- `input()` and `print()`.
- Loops and conditional statements.
- `time.time()` for measuring elapsed time.
- `split()`, `len()` and `zip()`.
- Mathematical calculations.
- Type conversion using `str()` and `float()`.
- File handling using `open()`, `read()` and `write()`.
- Debugging and problem-solving.

## Future Improvements

- Improve mistake detection to account for missing and extra characters.
- Add a leaderboard for multiple typing attempts.
- Create a graphical user interface.

## Author

Built as my first beginner Python project while learning Python programming and practising problem-solving.

**One project down, more to build!** 🚀