"""
This script is responsible to run my solvers against multiply puzzles, the aim being to test their capability, tracking these three key factors:
1. Solving a puzzle (Coverage) - True or False for if the puzzle was solved or not.
2. How much time they take - I have decided to cap each one at 2 minutes as there is the possibility they will be stuck searching for the right solution.
3. Which uses the most memory - This will be measured by looking at the peak in memory.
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
from func_timeout import func_timeout, FunctionTimedOut


def pre_generate_unique_puzzle_test_set(filename="unique_test_puzzles.csv"):
    """
    Creates 205 puzzles using my unique puzzle_generator, saving the puzzles in a string format in a csv file.
    The aim of this is to use these puzzles to see how my solvers compete when reaching the same solution.

    Args:
        filename (csv): new name of the file generated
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
            for _ in range(num_puzzles):
                grid = generate_single_solution_puzzle(
                    target_clues=num_target_clues)
                puzzle_str = "".join(map(str, grid.flatten()))
                actual_clues = np.count_nonzero(grid)
                writer.writerow([puzzle_count, difficulty,
                                actual_clues, puzzle_str])
                puzzle_count += 1

        print(f"Finished! {puzzle_count} puzzles saved to {filename}")


def pre_generate_random_puzzle_test_set(filename="coverage_test_puzzles.csv"):
    """
    Creates 750 puzzles using my randomized puzzle_generator, saving the puzzles in a string format in a csv file. 
    The aim of this is to instead compare how each solver manages to solve a variety of puzzles varying in density but now being open to find any valid solution.

    Args:
        filename (csv): new name of the file generated
    """

    # The clue density will range from 45 to 17 at decrements of -2 clues
    target_clue_ranges = range(45, 15, -2)
    puzzles_per_target = 50
    mutator = SudokuMutator()

    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Puzzle_ID", "target_clues", "quizzes"])
        puzzle_count = 0

        for target in target_clue_ranges:
            print(
                f"Generating {puzzles_per_target} puzzles with {target} clues...")
            for _ in range(puzzles_per_target):
                grid = mutator.generate_new_puzzle(target_clues=target)
                puzzle_str = "".join(map(str, grid.flatten()))
                writer.writerow([puzzle_count, target, puzzle_str])
                puzzle_count += 1

        print(f"Finished! {puzzle_count} puzzles saved to {filename}")


def pre_generate_16x16_test_set(filename="16x16_scaling_puzzles.csv"):
    """
    Generates 15 Giant Sudoku puzzles (5 Easy, 5 Medium, 5 Hard) for scaling tests.

    Args:
        filename (csv): new name of the file generated
    """

    mutator = SudokuMutator(size=16)
    puzzles = [
        ("Easy", 210, 5),
        ("Medium", 180, 5),
        ("Hard", 100, 5)
    ]

    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Puzzle_ID", "difficulty", "clues", "quizzes"])
        puzzle_count = 0

        for diff, target, count in puzzles:
            print(f"Generating {count} {diff} puzzles ({target} clues)...")
            for _ in range(count):
                grid = mutator.generate_new_puzzle(target_clues=target)
                puzzle_str = ",".join(map(str, grid.flatten()))
                writer.writerow([puzzle_count, diff, target, puzzle_str])
                puzzle_count += 1

    print(f"Finished! {puzzle_count} puzzles saved to {filename}")


def use_backtracking(puzzle_grid, timeout=120):
    """
    Function that calls my backtracking solver on a sudoku puzzle.
    This will track the time taken, if the puzzle is solved and the peak in memory used.

    Args:
        puzzle_grid (np.ndarray): unsolved sudoku puzzle
        timeout (int): 2 minute limit for the solver

    Returns:
        bt_time (seconds): time to solve the puzzle
        bt_solved (bool): if the solver worked or not
        peak_mem (MB): peak memory usage
    """
    board_bt = SudokuBoard(copy.deepcopy(puzzle_grid))
    csp_bt = board_to_CSP(board_bt)

    tracemalloc.start()
    start_bt = time.perf_counter()
    try:
        bt_solved = func_timeout(timeout, backtracking, args=(csp_bt,))
        bt_time = time.perf_counter() - start_bt
    except FunctionTimedOut:
        bt_solved = "timeout"
        bt_time = timeout

    _, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return bt_time, bt_solved, peak_mem / (1024 * 1024)


def use_ac3(puzzle_grid, timeout=120):
    """
    Function that calls my ac3 solver on a sudoku puzzle.
    This will track the time taken, if the puzzle is solved and the peak in memory used.

    Args:
        puzzle_grid (np.ndarray): unsolved sudoku puzzle
        timeout (int): 2 minute limit for the solver

    Returns:
        ac3_time (seconds): time to solve the puzzle
        ac3_solved (bool): if the solver worked or not
        peak_mem (MB): peak memory usage
    """
    board_ac3 = SudokuBoard(copy.deepcopy(puzzle_grid))
    csp_ac3 = board_to_CSP(board_ac3)

    tracemalloc.start()
    start_ac3 = time.perf_counter()
    try:
        func_timeout(timeout, ac3, args=(csp_ac3,))
        ac3_time = time.perf_counter() - start_ac3
        update_board_from_csp(board_ac3, csp_ac3)
        ac3_solved = np.count_nonzero(
            board_ac3.grid) == 81 or np.count_nonzero(board_ac3.grid) == 256
    except FunctionTimedOut:
        ac3_solved = "timeout"
        ac3_time = timeout

    _, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return ac3_time, ac3_solved, peak_mem / (1024 * 1024)


def use_z3(puzzle_grid, timeout=120):
    """
    Function that calls my z3 solver on a sudoku puzzle.
    This will track the time taken, if the puzzle is solved and the peak in memory used.

    Args:
        puzzle_grid (np.ndarray): unsolved sudoku puzzle
        timeout (int): 2 minute limit for the solver

    Returns:
        z3_time (seconds): time to solve the puzzle
        z3_solved (bool): if the solver worked or not
        peak_mem (MB): peak memory usage
    """
    board_z3 = puzzle_grid.copy()
    tracemalloc.start()
    start_z3 = time.perf_counter()
    try:
        result_z3_board = func_timeout(
            timeout, solve_sudoku_with_z3, args=(board_z3,))
        z3_time = time.perf_counter() - start_z3
        z3_solved = np.count_nonzero(
            result_z3_board) == 81 or np.count_nonzero(result_z3_board) == 256
    except FunctionTimedOut:
        z3_solved = "timeout"
        z3_time = timeout

    _, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return z3_time, z3_solved, peak_mem / (1024 * 1024)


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
        bt_time, bt_solved, peak_mem = use_backtracking(puzzle_grid)
        puzzle_results["Backtracking_Time"] = bt_time
        puzzle_results["Backtracking_Solved"] = bt_solved
        puzzle_results["Backtracking_Peak_Memory"] = peak_mem

        # --- TEST AC-3 ---
        ac3_time, ac3_solved, peak_mem = use_ac3(puzzle_grid)
        puzzle_results["AC3_Time"] = ac3_time
        puzzle_results["AC3_Solved"] = ac3_solved
        puzzle_results["AC3_Peak_Memory"] = peak_mem

        # --- TEST Z3 ---
        z3_time, z3_solved, peak_mem = use_z3(puzzle_grid)
        puzzle_results["Z3_Time"] = z3_time
        puzzle_results["Z3_Solved"] = z3_solved
        puzzle_results["Z3_Peak_Memory"] = peak_mem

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

    Note: I will not use their coverage (solved or not) as a metric as this generator is biased to backtracking. 
    It will be purely to compare how clue density affects the time taken to reach a single solution.  

    2nd Note: Generating puzzles can take quite a long time with the generator used in this case as we always verify if the puzzle is unique and need to recursively solve it at each stage. 
    That is why I have saved the generated puzzles and using a csv file to save them, to avoid the overhead of generating medium-hard puzzles.
    """

    results = []

    print(f"Using my unique generated puzzles to test solvers:")

    filename = "unique_test_puzzles.csv"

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

    for i in range(len(df)):
        row = df.iloc[i]
        puzzle_str = str(row['quizzes'])
        puzzle_grid = np.array([int(char)
                               for char in puzzle_str]).reshape((9, 9))

        puzzle_results = {"Puzzle_ID": str(row['Puzzle_ID'])}

        # --- TEST BACKTRACKING ---
        bt_time, bt_solved, peak_mem = use_backtracking(puzzle_grid)
        puzzle_results["Backtracking_Time"] = bt_time
        puzzle_results["Backtracking_Solved"] = bt_solved
        puzzle_results["Backtracking_Peak_Memory"] = peak_mem

        # --- TEST AC-3 ---
        ac3_time, ac3_solved, peak_mem = use_ac3(puzzle_grid)
        puzzle_results["AC3_Time"] = ac3_time
        puzzle_results["AC3_Solved"] = ac3_solved
        puzzle_results["AC3_Peak_Memory"] = peak_mem

        # --- TEST Z3 ---
        z3_time, z3_solved, peak_mem = use_z3(puzzle_grid)
        puzzle_results["Z3_Time"] = z3_time
        puzzle_results["Z3_Solved"] = z3_solved
        puzzle_results["Z3_Peak_Memory"] = peak_mem

        results.append(puzzle_results)

    csv_file = f"benchmark_results_unique_generated.csv"
    with open(csv_file, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"Benchmarking complete! Results saved to {csv_file}")


def run_benchmark_generated_first_valid_solution():
    """
    This benchmark test uses our valid randomly generated sudoku puzzles to test the solvers coverage, time taken and memory used.
    Generating puzzles this way is very quick and now we are able to test for the solvers coverage and see at which clue density they struggle. 
    """

    results = []

    print(f"Using my valid random generated puzzles to test solvers:")

    filename = "coverage_test_puzzles.csv"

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

    for i in range(len(df)):
        row = df.iloc[i]
        puzzle_str = str(row['quizzes'])
        puzzle_grid = np.array([int(char)
                               for char in puzzle_str]).reshape((9, 9))

        puzzle_results = {"Puzzle_ID": str(row['Puzzle_ID'])}

        # --- TEST BACKTRACKING ---
        bt_time, bt_solved, peak_mem = use_backtracking(puzzle_grid)
        puzzle_results["Backtracking_Time"] = bt_time
        puzzle_results["Backtracking_Solved"] = bt_solved
        puzzle_results["Backtracking_Peak_Memory"] = peak_mem

        # --- TEST AC-3 ---
        ac3_time, ac3_solved, peak_mem = use_ac3(puzzle_grid)
        puzzle_results["AC3_Time"] = ac3_time
        puzzle_results["AC3_Solved"] = ac3_solved
        puzzle_results["AC3_Peak_Memory"] = peak_mem

        # --- TEST Z3 ---
        z3_time, z3_solved, peak_mem = use_z3(puzzle_grid)
        puzzle_results["Z3_Time"] = z3_time
        puzzle_results["Z3_Solved"] = z3_solved
        puzzle_results["Z3_Peak_Memory"] = peak_mem

        results.append(puzzle_results)

    csv_file = f"benchmark_results_random_generated.csv"
    with open(csv_file, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"Benchmarking complete! Results saved to {csv_file}")


def run_benchmark_generated_16x16_first_solution():
    """
    This benchmark test uses our valid randomly generated sudoku puzzles to test the solvers coverage, time taken and memory used.
    The time limit in this case is especially important as these 16x16 puzzles can result in having a huge amount of possible combinations to explore. 
    """

    results = []

    print(f"Using my 16x16 valid random generated puzzles to test solvers:")

    filename = "16x16_scaling_puzzles.csv"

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

    for i in range(len(df)):
        row = df.iloc[i]
        diff = row.get('difficulty', 'Unknown')
        clues = row.get('clues', 'Unknown')
        puzzle_str = str(row['quizzes'])
        puzzle_grid = np.array(
            [int(x) for x in puzzle_str.split(',')]).reshape((16, 16))

        puzzle_results = {
            "Puzzle_ID": str(row['Puzzle_ID']),
            "Difficulty": diff,
            "Clues": clues
        }

        # --- TEST BACKTRACKING ---
        bt_time, bt_solved, peak_mem = use_backtracking(puzzle_grid)
        puzzle_results["Backtracking_Time"] = bt_time
        puzzle_results["Backtracking_Solved"] = bt_solved
        puzzle_results["Backtracking_Peak_Memory"] = peak_mem

        # --- TEST AC-3 ---
        ac3_time, ac3_solved, peak_mem = use_ac3(puzzle_grid)
        puzzle_results["AC3_Time"] = ac3_time
        puzzle_results["AC3_Solved"] = ac3_solved
        puzzle_results["AC3_Peak_Memory"] = peak_mem

        # --- TEST Z3 ---
        z3_time, z3_solved, peak_mem = use_z3(puzzle_grid)
        puzzle_results["Z3_Time"] = z3_time
        puzzle_results["Z3_Solved"] = z3_solved
        puzzle_results["Z3_Peak_Memory"] = peak_mem

        results.append(puzzle_results)

    csv_file = f"benchmark_results_16x16_random_generated.csv"
    with open(csv_file, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"Benchmarking complete! Results saved to {csv_file}")


if __name__ == "__main__":
    pre_generate_unique_puzzle_test_set()
    pre_generate_random_puzzle_test_set()
    run_benchmark_dataset()
    run_benchmark_generated_single_solution()
    run_benchmark_generated_first_valid_solution()
    pre_generate_16x16_test_set()
    run_benchmark_generated_16x16_first_solution()
