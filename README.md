# Number Guessing Game 🎲

## Overview

This is a simple command-line number guessing game built with Python. The program randomly selects a number between 1 and 100, and the player must guess it within a limited number of attempts. The game offers two difficulty levels: **easy** (10 attempts) and **hard** (5 attempts).

## Demo

![alt text](guessing.gif)

## How It Works

When you run the program:

1. The game displays a welcome logo and message.
2. The player chooses a difficulty:

   * **Easy** → 10 attempts.
   * **Hard** → 5 attempts.
3. The player makes guesses until they either:

   * Guess the number correctly, or
   * Run out of attempts.
4. The game provides hints like **"Too High"** or **"Too Low"** after each guess.

## How to Run

1. Make sure you have **Python 3.7+** installed.
2. Clone or download the project files.
3. Open a terminal in the project folder.
4. Run the script with:

```bash
python main.py
```

5. Follow the on-screen instructions to play.

## Resources

* [ASCII Art Generator](https://ascii.co.uk/art) – Used for the game’s logo.
* [Python random module](https://docs.python.org/3/library/random.html) – For generating random numbers.
