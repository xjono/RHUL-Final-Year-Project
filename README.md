# Final Year Project - Sudoku Solver
This final year project is about Sudoku and understanding how simple AI techniques and algorithms can be applied to solve it. In this README I will cover a short introduction to my final year project, have instructions on how to setup and and run my various components and the projects license.

## Table of Contents
- [Introduction]
- [Installation/Setup]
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

4. Once activated to install all the libraries needed run
    ```
    pip install -r requirements.txt
    ```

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