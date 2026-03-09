# Final Year Project - Sudoku Solver
This final year project is about Sudoku and understanding how simple AI techniques and algorithms can be applied to solve it. In this README I will cover a short introduction to my final year project, have instructions on how to setup and and run my various components and the projects license.

## Table of Contents
- [Introduction]
- [Installation/Setup]
- [Project Layout]
- [Usage] 
- [License]
- ...

## Introduction

Sudoku is a simple but interesting puzzle. It allows us to test our critical thinking and logic skills. It is a puzzle that involves filling the grid with the correct combination of numbers ranging from 1-9. The rules are simple being there must be no duplicates in any same row, column or inner 3x3 outlined box. My code shows this with a simple GUI that the user can interact with being able to make their own puzzle or generate one to then try to solve. 

My project will have the basic requirements for any sudoku puzzle but will be focusing on the solver side of things. I will be researching how different solvers act and how Sudoku (a Contraint Satisfaction Problem) can be solved.

## Installation
1. To clone my project repository, choose a location and in any terminal run:
    ```
    git clone https://gitlab.cim.rhul.ac.uk/zlac181/PROJECT.git
    ```
2. To ensure you can run everything with no issues it is strongly recommended to make and use a virtual environment. 
    ```
    python3 venv myenv # WINDOWS
    
    virtualenv myvenv # LINUX (need to do this first: pip install virtualenv)
    ```
    (What this is simply is an environment with all the necessary requirements to run my programs in my repository). To activate it run:

    ```
    myenv/Scripts/Activate.ps1 # WINDOWS powershell terminal

    source myenv/bin/activate # LINUX
    ```

3. Once activated to install all the libraries needed run
    ```
    pip install -r requirements.txt
    ```

4. If you want to use the dataset (optional) to generate the puzzles you will need to visit this website -> [dataset](https://www.kaggle.com/datasets/bryanpark/sudoku/data) and download the dataset as a zip from the download button on the top right. 

5. Then once dowloaded extract the csv from the zip and place it in the folder "datasets" in the documents folder. (if non-existant create it) 

## Project Layout

The project follows a modular architecture to seperate the core logic from the graphical interface and the solving algorithms. 

- `documents/` : All my reports and additional documents for my project.

- `product/` : The main directory for all my code. 

    - `core/` : Contains the fundamental logic and data structures for my puzzles.

        - `csp_foundation.py` : Base principle for any Constraint Satisfaction Problem.

        - `eight_queens.py` : Implementation of the 8-Queens Early Deliverable.

        - `sudoku_board.py` : Logic and backbone for Sudoku Puzzle.

        - `validator.py` : Function to verify if a given sudoku solution meets all constraints.

    - `gui/` : Contains the graphical user interface logic.

        - `simple_gui.py` : The main interface code for my Sudoku puzzle (using PySide6). 

    - `solvers/` : Houses the algorithmic AI solvers.

        - `backtracking.py` : Implementation of the recursive backtracking algorithm. 

        - `ac3.py` : Implementation of the Arc Consistency algorithm.

        - `acyclic_cg.py` : Implementation of the Acyclic Constraint Graph algorithm with cut set conditioning.

    - `tests/` : Unit tests to ensure reliability and code corectness (using pytest).

    - `run_gui.py` : The entry point script to launch the application.

-  `.gitignore` : The list of files excluded from my commits.

-  `.pylintrc` : Enforcing coding standards. 

- `.gitlab-ci.yml` : My configuration for Continuous Integration pipeline.

- `diary.md` : Project log documenting weekly progress and supervisor meetings.

- `requirements.txt` : List of Python dependencies required to run the project.

## Usage
To run my proof of concept programs make sure you are in the right directory (product) this is where all my code is.

To get a solution for the eight_queens problem go to the core directory and run: 
```
python3 eight_queens.py
```
I have merged the rest of the proof of concepts and can be visible with running this command in the product directory.
```
python3 run_gui.py
```
I am also working on having tests, this can be run using the following command in the product directory:
```
python -m pytest
```

Screenshots of my project to show how each button works, steps, etc..

## License

All the code in this repository is of my own work. 
I am using PySide6 to make my GUI and it is licensed under the LGPLv3.  