"""
This script is responsible to run my solvers against multiply puzzles, the aim being to test their capability, tracking these three key factors:
1. Solving a puzzle (Coverage)
2. How much time they take
3. How much memory is used
I will test them with different environemnts and explore how they compare using a csv file.
"""

import time
import csv
import os
import copy
import pandas as pd
import numpy as np
from core.sudoku_board import SudokuBoard
from generate_puzzle.sudoku_generator_random import SudokuMutator
from generate_puzzle.sudoku_generator_single_solution import generate_puzzle as generate_single_solution_puzzle
from core.sudoku_csp_adapter import board_to_CSP, update_board_from_csp
from solvers.backtracking_csp import backtracking
from solvers.ac3 import ac3
from solvers.z3_solver import solve_sudoku_with_z3


def generate_puzzles(num_of_puzzles):
    """
    Creates X amount of puzzles using my puzzle_generator

    Args:
        num_of_puzzles (int): number of puzzles to generate
    """
    pass


def run_benchmark_dataset_():
    """
    Uses pre-made puzzles from a dataset and tests my solvers, outputting to a CSV.
    """
    results = []

    print(f"Using {500} puzzles from subset of online dataset to test solvers:")

    filename = "500_sudoku_puzzles.csv"

    current_folder = os.path.dirname(os.path.abspath(__file__))
    target_csv_path = os.path.join(
        current_folder, "..", "documents", "datasets", filename)
    target_csv_path = os.path.abspath(target_csv_path)

    try:
        df = pd.read_csv(target_csv_path, dtype=str)
    except FileNotFoundError:
        print(
            f"Could not find the dataset at {target_csv_path}.\n Skipping this benchmark test.")
        return None

    all_clue_counts = []

    for i in range(len(df)-1):
        row = df.iloc[i]
        puzzle_str = str(row['quizzes'])
        puzzle_grid = np.array([int(char)
                               for char in puzzle_str]).reshape((9, 9))

        puzzle_results = {"Puzzle_ID": i + 1}

        all_clue_counts.append(np.count_nonzero(puzzle_grid))

        # --- TEST BACKTRACKING ---
        board_bt = SudokuBoard(copy.deepcopy(puzzle_grid))
        csp_bt = board_to_CSP(board_bt)
        start_bt = time.perf_counter()
        backtracking(csp_bt)
        puzzle_results["Backtracking_Time"] = time.perf_counter() - start_bt
        puzzle_results["Backtracking_Solved"] = backtracking(csp_bt)
        # puzzle_results["Backtracking_Memory"] = Mem

        # --- TEST AC-3 ---
        board_ac3 = SudokuBoard(copy.deepcopy(puzzle_grid))
        csp_ac3 = board_to_CSP(board_ac3)
        start_ac3 = time.perf_counter()
        ac3(csp_ac3)
        update_board_from_csp(board_ac3, csp_ac3)
        ac3_solved = np.count_nonzero(board_ac3.grid) == 81
        puzzle_results["AC3_Time"] = time.perf_counter() - start_ac3
        puzzle_results["AC3_Solved"] = ac3_solved
        # puzzle_results["AC3_Memory"] = Mem

        # --- TEST Z3 ---
        board_z3 = copy.deepcopy(puzzle_grid)
        start_z3 = time.perf_counter()
        result_z3_board = solve_sudoku_with_z3(board_z3)
        puzzle_results["Z3_Time"] = time.perf_counter() - start_z3
        z3_solved = np.count_nonzero(result_z3_board) == 81
        puzzle_results["Z3_Solved"] = z3_solved
        # puzzle_results["Z3_Memory"] = Mem

        results.append(puzzle_results)

    csv_file = f"benchmark_results_dataset.csv"
    with open(csv_file, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"Benchmarking complete! Results saved to {csv_file}")

    avg_clues = sum(all_clue_counts) / len(all_clue_counts)
    print(f"--- Dataset Analysis ---")
    print(f"Total Puzzles: {len(all_clue_counts)}")
    print(f"Average Clues: {avg_clues:.2f}")
    # relatively skewed puzzles - all have atleast 1/3 making them relatively "easy" for my solvers.
    print(f"Min/Max Clues: {min(all_clue_counts)} / {max(all_clue_counts)}")


def run_benchmark2():
    pass


def run_benchmark3():
    pass


def run_benchmark4():
    pass


if __name__ == "__main__":
    run_benchmark_dataset_()
