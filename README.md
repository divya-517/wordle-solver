# Wordle Game & Solver

A Python implementation of the popular Wordle game with an integrated solver that recommends optimal guesses based on remaining candidate words.

## Features

- Playable Wordle game in the terminal
- Correct Wordle scoring logic (handles duplicate letters)
- Word filtering algorithm that narrows possible solutions
- Guess recommendation system based on letter frequency analysis

## Technologies

- Python
- Basic algorithm design
- Data filtering and scoring logic

## How It Works

The solver works by:

1. Evaluating feedback patterns (Green, Yellow, Gray)
2. Filtering possible candidate words that match the feedback
3. Scoring remaining words based on letter frequency
4. Suggesting the highest-information guesses

This simulates how an optimal Wordle strategy eliminates possibilities efficiently.

## How to Run

Clone the repository and run:

```
python3 wordle.py
```

Enter guesses in the terminal.  
The solver will suggest strong guesses based on remaining possibilities.

## Files

```
wordle-project
│
├── wordle.py      # Main playable game
├── solver.py      # Solver and filtering logic
├── words.txt      # Word list
└── README.md
```