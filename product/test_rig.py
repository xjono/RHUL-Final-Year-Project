"""
This script is responsible to run my solvers against multiply puzzles, the aim being to test their capability, tracking these three key factors:
1. Solving a puzzle (Coverage)
2. How much time they take
3. Which uses the most memory
I will test them with different environemnts and explore how they compare, using graphs and plots while tracking their data in a csv format.
"""

import time
import csv
import os
import copy
import tracemalloc
import pandas as pd
import numpy as np
from core.sudoku_board import SudokuBoard
from generate_puzzle.sudoku_generator_random import SudokuMutator
from generate_puzzle.sudoku_generator_single_solution import generate_puzzle as generate_single_solution_puzzle
from core.sudoku_csp_adapter import board_to_CSP, update_board_from_csp
from solvers.backtracking_csp import backtracking
from solvers.ac3 import ac3
from solvers.z3_solver import solve_sudoku_with_z3


def pre_generate_puzzle_test_set(filename="my_test_puzzles.csv"):
    """
    Creates X amount of puzzles using my puzzle_generator, saving the puzzles in a string format in a csv file. 

    Args:
        num_of_puzzles (int): number of puzzles to generate
    """

    puzzles = [
        ("Easy", 45, 100),
        ("Medium", 35, 75),
        ("Hard", 25, 30)
    ]

    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Puzzle_ID", "difficulty", "clues", "quizzes"])
        puzzle_count = 0

        for difficulty, num_target_clues, num_puzzles in puzzles:
            print(f"Generating {num_puzzles} {difficulty} puzzles...")
            for i in range(num_puzzles):
                grid = generate_single_solution_puzzle(
                    target_clues=num_target_clues)
                puzzle_str = "".join(map(str, grid.flatten()))
                actual_clues = np.count_nonzero(grid)
                writer.writerow([puzzle_count, difficulty,
                                actual_clues, puzzle_str])
                puzzle_count += 1

        print(f"Finished! {puzzle_count} puzzles saved to {filename}")


def run_benchmark_dataset():
    """
    Uses pre-made puzzles from a dataset and tests my solvers, outputting their resuls to a CSV.
    """

    # This list will contain three metrics for each solver
    # (If the solver solved the puzzle (bool), how long it took (seconds), peak memory usage (MB))
    results = []

    print(
        f"Using {1000} puzzles, a subset of an online dataset to test solvers:")

    filename = "1000_sudoku_puzzles.csv"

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

    for i in range(len(df)):
        row = df.iloc[i]
        puzzle_str = str(row['quizzes'])
        puzzle_grid = np.array([int(char)
                               for char in puzzle_str]).reshape((9, 9))

        puzzle_results = {"Puzzle_ID": i + 1}

        all_clue_counts.append(np.count_nonzero(puzzle_grid))

        # --- TEST BACKTRACKING ---
        board_bt = SudokuBoard(copy.deepcopy(puzzle_grid))
        csp_bt = board_to_CSP(board_bt)
        tracemalloc.start()
        start_bt = time.perf_counter()
        bt_solved = backtracking(csp_bt)
        bt_time = time.perf_counter() - start_bt
        current_mem, peak_mem = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        puzzle_results["Backtracking_Time"] = bt_time
        puzzle_results["Backtracking_Solved"] = bt_solved
        puzzle_results["Backtracking_Peak_Memory"] = peak_mem / (1024 * 1024)

        # --- TEST AC-3 ---
        board_ac3 = SudokuBoard(copy.deepcopy(puzzle_grid))
        csp_ac3 = board_to_CSP(board_ac3)
        tracemalloc.start()
        start_ac3 = time.perf_counter()
        ac3(csp_ac3)
        ac3_time = time.perf_counter() - start_ac3
        current_mem, peak_mem = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        update_board_from_csp(board_ac3, csp_ac3)
        ac3_solved = np.count_nonzero(board_ac3.grid) == 81
        puzzle_results["AC3_Time"] = ac3_time
        puzzle_results["AC3_Solved"] = ac3_solved
        puzzle_results["AC3_Peak_Memory"] = peak_mem / (1024 * 1024)

        # --- TEST Z3 ---
        board_z3 = puzzle_grid.copy()
        tracemalloc.start()
        start_z3 = time.perf_counter()
        result_z3_board = solve_sudoku_with_z3(board_z3)
        z3_time = time.perf_counter() - start_z3
        current_mem, peak_mem = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        z3_solved = np.count_nonzero(result_z3_board) == 81
        puzzle_results["Z3_Time"] = z3_time
        puzzle_results["Z3_Solved"] = z3_solved
        puzzle_results["Z3_Peak_Memory"] = peak_mem / (1024 * 1024)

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


def run_benchmark_generated_single_solution():
    """
    This benchmark test uses our unique generated sudoku puzzles to test the solvers time taken and memory used.
    Note: We do not use their coverage (solved or not) as a metric as this generator is biased to backtracking.  
    2nd Note: Generating puzzles can take quite a long time with the generator used in this case as we always verify if the puzzle is unique and need to recursively solve it at each stage. 
    That is why I have saved the generated puzzles and using a csv file to save them, to avoid the overhead of generating medium-hard puzzles.
    """

    results = []

    print(f"Using my unique generated puzzles to test solvers:")

    filename = "my_test_puzzles.csv"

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

    for i in range(len(df)-1):
        row = df.iloc[i]
        puzzle_str = str(row['quizzes'])
        puzzle_grid = np.array([int(char)
                               for char in puzzle_str]).reshape((9, 9))

        puzzle_results = {"Puzzle_ID": str(row['Puzzle_ID'])}

        # --- TEST BACKTRACKING ---
        board_bt = SudokuBoard(copy.deepcopy(puzzle_grid))
        csp_bt = board_to_CSP(board_bt)
        tracemalloc.start()
        start_bt = time.perf_counter()
        bt_solved = backtracking(csp_bt)
        bt_time = time.perf_counter() - start_bt
        current_mem, peak_mem = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        puzzle_results["Backtracking_Time"] = bt_time
        puzzle_results["Backtracking_Solved"] = bt_solved
        puzzle_results["Backtracking_Peak_Memory"] = peak_mem / (1024 * 1024)

        # --- TEST AC-3 ---
        board_ac3 = SudokuBoard(copy.deepcopy(puzzle_grid))
        csp_ac3 = board_to_CSP(board_ac3)
        tracemalloc.start()
        start_ac3 = time.perf_counter()
        ac3(csp_ac3)
        ac3_time = time.perf_counter() - start_ac3
        current_mem, peak_mem = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        update_board_from_csp(board_ac3, csp_ac3)
        ac3_solved = np.count_nonzero(board_ac3.grid) == 81
        puzzle_results["AC3_Time"] = ac3_time
        puzzle_results["AC3_Solved"] = ac3_solved
        puzzle_results["AC3_Peak_Memory"] = peak_mem / (1024 * 1024)

        # --- TEST Z3 ---
        board_z3 = puzzle_grid.copy()
        tracemalloc.start()
        start_z3 = time.perf_counter()
        result_z3_board = solve_sudoku_with_z3(board_z3)
        z3_time = time.perf_counter() - start_z3
        current_mem, peak_mem = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        z3_solved = np.count_nonzero(result_z3_board) == 81
        puzzle_results["Z3_Time"] = z3_time
        puzzle_results["Z3_Solved"] = z3_solved
        puzzle_results["Z3_Peak_Memory"] = peak_mem / (1024 * 1024)

        results.append(puzzle_results)

    csv_file = f"benchmark_results_unique_generated.csv"
    with open(csv_file, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"Benchmarking complete! Results saved to {csv_file}")


def run_benchmark4():
    pass


if __name__ == "__main__":
    pre_generate_puzzle_test_set()
    run_benchmark_dataset()
    run_benchmark_generated_single_solution()
