# Final Year Project - Sudoku Solver
This final year project is about Sudoku and understanding how simple AI techniques and algorithms can be applied to solve it and general CSP problems. In this README I will cover a short introduction to my final year project, have instructions on how to setup and and run my various components and the projects license.

## Table of Contents
- [Introduction]
- [Installation/Setup]
- [Project-Layout]
- [Usage] 
- [License]

## Introduction

Sudoku is a simple but interesting puzzle. It allows us to test our critical thinking and logic skills. It is a puzzle that involves filling the grid with the correct combination of numbers ranging from 1-9. The rules are simple being there must be no duplicates in any same row, column or inner 3x3 outlined box. My code shows this with a simple GUI that the user can interact with being able to make their own puzzle or generate one to then try to solve. 

My project will have the basic requirements for any sudoku puzzle but will be focusing on the solver side of things. I will be researching how different solvers act and how Sudoku (a Contraint Satisfaction Problem) can be solved.

## Installation
1. To clone my project repository, choose a location and in any terminal run:
    ```
    git clone https://github.com/xjono/RHUL-Final-Year-Project.git
    ```
2. To ensure you can run everything with no issues it is strongly recommended to make and use a virtual environment. 
    ```
    python3 venv myenv # WINDOWS
    
    virtualenv myvenv # LINUX (need to do this first: pip install virtualenv)
    ```
    (Simply this is an environment for all the necessary requirements to run my programs in my repository). To activate it run:

    ```
    myenv/Scripts/Activate.ps1 # WINDOWS powershell terminal

    source myenv/bin/activate # LINUX
    ```

3. Once activated to install all the libraries needed run
    ```
    pip install -r requirements.txt
    ```

4. The project uses this [dataset](https://www.kaggle.com/datasets/bryanpark/sudoku/data) and if you are intrigued you can download this and use it in my test-script (this is optional as I have included all the datasets needed in my documents/datasets folder) 

## Project-Layout

The project follows a modular architecture to seperate the core logic from the graphical interface and the solving algorithms. 

- `documents/` : All my reports and additional documents for my project.

    - `datasets/` : Has all my sudoku puzzles used in my benchmark tests.

- `product/` : The main directory for all my code. 

    - `core/` : Contains the fundamental logic and data structures for my puzzles.

        - `csp_foundation.py` : Base principle for any Constraint Satisfaction Problem.

        - `dataset_handler/` : File responsible with accessing the downloaded dataset.

        - `eight_queens.py` : Implementation of the 8-Queens Early Deliverable.

        - `sudoku_board.py` : Logic and backbone for Sudoku Puzzle.

        - `sudoku_csp_adapter/` : Sudoku puzzle logic that is shaped into the principled structure of a csp, using the csp_foundation.py file.  

        - `validator.py` : Function to verify if a given sudoku solution meets all constraints.

    - `generate_puzzle/` : Directory for my puzzle generation code.

        - `sudoku_generator_random/` : Random sudoku puzzle generator.

        - `sudoku_generator_single_solution/` : Random and unique sudoku puzzle generator (as the name suggests puzzles that will have only 1 valid solution).

    - `gui/` : Contains the graphical user interface logic.

        - `simple_gui.py` : The main interface code for my Sudoku puzzle (using PySide6). 

    - `results/` : Contains the data outputted from my test_script.py

    - `saved_puzzles/` : Directory to save and load puzzles from/to the GUI.

    - `solvers/` : Houses the algorithmic AI solvers.

        - `backtracking.py` : Implementation of the recursive backtracking algorithm. 

        - `ac3.py` : Implementation of the Arc Consistency algorithm.

        - `z3_solver.py` : Implementation of Z3 Theorem SMT solver.

    - `tests/` : Unit tests to ensure reliability and code corectness (using pytest).

    - `run_gui.py` : The entry point script to launch the application.

    - `test_rig.py` : The entry point script to test and compare my solvers with benchmark tests.

    - `analyze_results.py` : The entry point script to read the data, output logs and create graphs from the results generated from the test_rig script.

-  `.gitignore` : The list of files excluded from my commits.

-  `.pylintrc` : Enforcing coding standards. 

- `.gitlab-ci.yml` : My configuration for Continuous Integration pipeline.

- `diary.md` : Project log documenting weekly progress and supervisor meetings.

- `requirements.txt` : List of Python dependencies required to run the project.

## Usage
To run my programs make sure you are in the right directory (product) this is where all my code is.

To get a solution for the eight_queens problem go to the core directory and run: 
```
python3 eight_queens.py
```
To run my Sudoku solver GUI run the following command:
```
python3 run_gui.py
```
And if you want to experiment with running my test script and get graph reports from the data run these two commands in this order:
```
python3 test_rig.py

python3 analyze_results.py
```
Some tests have been made for my backend logic, you can see this by using the following command in the product directory:
```
python -m pytest
```

### In the GUI

A splash screen will appear when you run my project run_gui and then transition into my main application screen. The buttons and features available are quite self explanatory as everything is labelled with its function.

Briefly:

- The **first** combo box allows you to select the puzzle size. This defaults to a 9x9 Sudoku puzzle but can be changed to a 16x16 Sudoku puzzle.

- The **second** combo box allows you to select the solver. The chosen solver will be used when the Solve button is pressed.

- **Solve**: runs the selected solver on the current puzzle present displayed on the board.

- **Clear**: clears the board and resets the metrics panel.

- **Genereate**: generates a new Sudoku puzzle with the number of clues specified.

- **Save**: saves the current puzzle on the board to a CSV file on your device.

- **Load**: loads a previously saved puzzle from a CSV file onto the board. The grid size will automatically switch to match the loaded puzzle.

- **Number of Clues**: sets a number of filled cells when generating a new puzzle. Must be between 1 and 81 for a 9x9 grid, or 1 and 256 for a 16x16 grid.

## License

All the code in this repository is of my own work.

**PySide6** used to make my GUI (Licensed under the LGPLv3).

**Z3 Theorem** used for the SMT solver backend (Licensed under MIT).
