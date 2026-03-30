"""
This file handles how my project uses the dataset from Kaggle (https://www.kaggle.com/datasets/bryanpark/sudoku/data).
The dataset is a CSV file where each row has a string of numbers 1-9, the first string is the unsolved problem and beside is its solution.
"""

import numpy as np
import pandas as pd
import random
import os


def get_kaggle_sudoku_puzzle(filename):
    """
    Reads the Kaggle Sudoku CSV file and picks a random puzzle to return for the GUI to display.
    """

    current_folder = os.path.dirname(os.path.abspath(__file__))
    target_csv_path = os.path.join(
        current_folder, "..", "..", "documents", "datasets", filename)
    target_csv_path = os.path.abspath(target_csv_path)

    try:
        df = pd.read_csv(target_csv_path, dtype=str)
    except FileNotFoundError:
        print(
            f"Could not find the dataset at {target_csv_path}.\n Using the app's built in sudoku generator")
        return None, False

    random_index = random.randint(0, len(df)-1)
    row = df.iloc[random_index]

    puzzle_str = str(row['quizzes'])
    puzzle_grid = np.array([int(char) for char in puzzle_str]).reshape((9, 9))

    # An idea is to use this to compare to my solvers solution.
    # solution_str = str(row['solutions'])
    # solution_grid = np.array([int(char) for char in solution_str]).reshape((9, 9))

    return puzzle_grid, True
