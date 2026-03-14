"""
GUI component for my Final year Project.
"""


import numpy as np
import time
from PySide6.QtWidgets import (
    QMainWindow, QLabel, QWidget, QGridLayout, QLineEdit, QPushButton, QHBoxLayout, QMessageBox, QComboBox, QVBoxLayout
)
from PySide6.QtGui import QFont, QIntValidator
from PySide6.QtCore import Qt, QSize

from core.sudoku_board import SudokuBoard as BackendSudokuBoard
from core.validator import SudokuValidator
from core.sudoku_csp_adapter import board_to_CSP, update_board_from_csp
from solvers.ac3 import ac3
from solvers.backtracking_csp import backtracking
from solvers.z3_solver import solve_sudoku_with_z3
from generate_puzzle.sudoku_generator_single_solution import generate_puzzle
from generate_puzzle.sudoku_generator_random import SudokuMutator
from core.dataset_handler import get_kaggle_sudoku_puzzle

font = QFont("Inter", 18, QFont.Weight.Bold)
button_font = QFont("Inter", 14, QFont.Weight.Bold)


class SudokuCell(QLineEdit):
    """
    Creates the cells used in the Sudoku puzzle.

    Args:
        QLineEdit: Inherits the properties of the Pyside6.QTWidgets.QLineEdit
    """

    def __init__(self, row, col):
        """
        Initialise the SudokuCell object.

        Args:
            row (int): the row the cell is placed
            col (int): the column the cell is placed
        """

        super().__init__()
        self.row = row
        self.col = col
        self.setFixedSize(QSize(40, 40))
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setMaxLength(1)
        self.setFont(font)
        self.setValidator(QIntValidator(1, 9))

        self.setStyleSheet(self.get_cell_style())

    def get_cell_style(self):
        """
        Helper function to set the style for each cell.
        """

        border_top = "2px solid #D0D0D0"
        border_right = "2px solid #D0D0D0"
        border_bottom = "2px solid #D0D0D0"
        border_left = "2px solid #D0D0D0"

        if self.col in (2, 5):  # thickens the border of the cells to mark the puzzle clearly
            border_right = "3px solid #333333"

        if self.row in (2, 5):  # thickens the border of the cells to mark the puzzle clearly
            border_bottom = "3px solid #333333"

        block_row = self.row // 3
        block_col = self.col // 3

        if (block_row + block_col) % 2 == 0:  # puts a slight shade on the 3x3 blocks in the puzzle
            background_color = "#FFFFD2"
        else:
            background_color = "#FFFFFF"

        return f"""
            QLineEdit {{
                padding: 0px;
                background-color: {background_color};
                color: #333333;
                text-align: center;
                border-top: {border_top};
                border-right: {border_right};
                border-bottom: {border_bottom};
                border-left: {border_left};
                margin: -1px;
            }}
            QLineEdit:hover {{
                background-color: #C2E0FF;
            }}
        """


class SudokuBoardWidget(QWidget):
    """
    Creates the Sudoku Board puzzle with the SudokuCell class.

    Args:
        QWidget: Inherits the properties of the Pyside6.QTWidgets.QWidget
    """

    def __init__(self):
        """
        Initialise the SudokuBoardWidget object.
        """

        super().__init__()
        self.cells = {}
        self.init_board_layout()

    def init_board_layout(self):
        """
        Initialise the SudokuBoardWidget layout using the SudokuCell.
        """

        grid_layout = QGridLayout(self)
        grid_layout.setSpacing(0)
        grid_layout.setContentsMargins(0, 0, 0, 0,)

        for row in range(9):
            for col in range(9):
                cell = SudokuCell(row, col)
                grid_layout.addWidget(cell, row, col)
                # store the references to the cells (later needed to add solutions/let solvers work)
                self.cells[(row, col)] = cell

        self.setLayout(grid_layout)

    def clear_board(self):
        """
        Helper function mapped to the Clear Button to clear the gui's board.
        """

        for cell in self.cells.values():
            cell.clear()

    def display_puzzle(self, board_data):
        """
        Function to display the sudoku puzzle on the gui.

        Args:
            board_data (numpy.ndarray): a sudoku puzzle preset
        """

        for row in range(9):
            for col in range(9):
                value = board_data[row][col]
                if value != 0:  # with this condition it will only display the already existing numbers
                    self.cells[(row, col)].setText(str(value))
                else:
                    self.cells[(row, col)].clear()

    def get_puzzle_data(self):
        """
        This function is responsible to get all the values from the current board shown in the GUI to use in the backend.
        """

        board_data = []  # creates an all zero empty grid
        for i in range(9):
            row = [0, 0, 0, 0, 0, 0, 0, 0, 0]
            board_data.append(row)

        for (row, col), cell in self.cells.items():
            if cell.text().isdigit():
                board_data[row][col] = int(cell.text())

        return board_data

    def generate_static_template(self):
        """
        Helper function to generate a static sudoku puzzle to test with (need to look into how to store/generate puzzles)
        """

        self.clear_board()

        sudoku_puzzle = [
            [6, 5, 9, 0, 1, 0, 2, 8, 0],
            [1, 0, 0, 0, 5, 0, 0, 3, 0],
            [2, 0, 0, 8, 0, 0, 0, 1, 0],
            [0, 0, 0, 1, 3, 5, 0, 7, 0],
            [8, 0, 0, 9, 0, 0, 0, 0, 2],
            [0, 0, 3, 0, 7, 8, 6, 4, 0],
            [3, 0, 2, 0, 0, 9, 0, 0, 4],
            [0, 0, 0, 0, 0, 1, 8, 0, 0],
            [0, 0, 8, 7, 6, 0, 0, 0, 0]
        ]
        self.display_puzzle(sudoku_puzzle)


class SudokuWindow(QMainWindow):
    """
    Creates the SudokuWindow to show the SudokuBoard on the gui.

    Args:
        QMainWindow: Inherits the properties of the Pyside6.QTWidgets.QMainWindow
    """

    def __init__(self):
        """
        Initialise the SudokuWindow object.
        """

        super().__init__()
        self.setWindowTitle("Sudoku GUI")
        self.setMinimumSize(QSize(500, 500))

        self.board = SudokuBoardWidget()

        container = QWidget()

        self.main_layout = QHBoxLayout(container)

        button_container = QWidget()
        button_layout = QHBoxLayout(button_container)
        button_layout.setContentsMargins(0, 0, 0, 0)
        button_layout.setSpacing(15)

        data_container = QWidget()
        data_button_layout = QHBoxLayout(data_container)
        data_button_layout.setContentsMargins(0, 0, 0, 0)
        data_button_layout.setSpacing(15)

        self.solver_options = QComboBox()
        self.solver_options.addItems(["Backtracking", "AC3", "Z3"])
        self.solver_options.setFixedSize(150, 45)

        self.solve_button = QPushButton("Solve")
        self.solve_button.setFont(button_font)
        self.solve_button.setFixedSize(150, 45)
        self.solve_button.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50; 
                color: white; 
                border-radius: 8px; 
                border: none;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background-color: #45A049;
            }
            QPushButton:pressed {
                background-color: #3E8E41;
            }
        """)

        self.clear_button = QPushButton("Clear")
        self.clear_button.setFont(button_font)
        self.clear_button.setFixedSize(150, 45)
        self.clear_button.setStyleSheet("""
            QPushButton {
                background-color: #FF2E2E; 
                color: white; 
                border-radius: 8px; 
                border: none;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background-color: #FF0000;
            }
            QPushButton:pressed {
                background-color: #A30000;
            }
        """)

        self.generate_button = QPushButton("Generate")
        self.generate_button.setFont(button_font)
        self.generate_button.setFixedSize(150, 45)
        self.generate_button.setStyleSheet("""
            QPushButton {
                background-color: #4169E1; 
                color: white; 
                border-radius: 8px; 
                border: none;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background-color: #214CCE;
            }
            QPushButton:pressed {
                background-color: #1E46BD;
            }
        """)

        button_layout.addWidget(self.solver_options)
        button_layout.addWidget(self.solve_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addWidget(self.generate_button)

        self.left_panel = QWidget()
        self.left_layout = QVBoxLayout(self.left_panel)
        self.left_layout.addWidget(
            self.board, alignment=Qt.AlignmentFlag.AlignCenter)
        self.left_layout.addWidget(button_container)

        self.right_sidebar = QWidget()
        self.right_sidebar.setFixedWidth(200)
        self.right_sidebar.setStyleSheet(
            "background-color: #565C61; border-left: 1px solid #3C4043; border-radius: 10px;")
        self.right_sidebar_layout = QVBoxLayout(self.right_sidebar)

        self.metrics_label = QLabel("Metrics + Data")
        self.metrics_label.setFont(button_font)
        self.right_sidebar_layout.addWidget(self.metrics_label)

        self.time_label = QLabel("Time: 0.0000s")
        self.cells_solved_num = QLabel("Cells solved: 0")
        self.puzzle_status = QLabel("Board status: In progress...")

        self.right_sidebar_layout.addWidget(self.puzzle_status)
        self.right_sidebar_layout.addWidget(self.time_label)
        self.right_sidebar_layout.addWidget(self.cells_solved_num)

        self.main_layout.addWidget(self.left_panel)
        self.main_layout.addWidget(self.right_sidebar)

        self.clear_button.clicked.connect(self.board.clear_board)
        self.clear_button.clicked.connect(self.reset_metrics)

        self.generate_button.clicked.connect(
            self.generate_new_puzzle)
        self.generate_button.clicked.connect(self.reset_metrics)

        self.solve_button.clicked.connect(self.run_solver)

        self.setCentralWidget(container)

    def run_solver(self):
        """
        This function is responsible to run the chosen solver using the data from the gui.
        note: will need to change this to use a "solver selection menu" so that it does not default to one solver all the time.
        """

        gui_data = self.board.get_puzzle_data()
        backend_board = BackendSudokuBoard(gui_data)

        if not SudokuValidator.is_valid(SudokuValidator, backend_board.get_grid()):
            self.puzzle_status.setText("Board status: Cannot solve")
            QMessageBox.warning(
                self, "ERROR", "This puzzle cannot be solved! There is an already existing duplicate")
            return

        selected_solver = self.solver_options.currentText()

        if selected_solver == "Backtracking":
            self._solve_backtracking_csp(backend_board)
        elif selected_solver == "AC3":
            self._solve_ac3(backend_board)
        elif selected_solver == "Z3":
            self._solve_z3(gui_data)

    def reset_metrics(self):
        """
        Clears the right_sidebar display.
        """

        self.time_label.setText("Time: 0.0000s")
        self.cells_solved_num.setText("Cells solved: 0")
        self.puzzle_status.setText("Board status: In progress...")

    def _solve_backtracking_csp(self, board):
        """
        Solver function for the GUI using backtracking

        Args:
            board: sudoku board data
        """

        start_time = time.perf_counter()
        csp_instance = board_to_CSP(board)
        current_count = np.count_nonzero(board.grid)

        if backtracking(csp_instance):
            end_time = time.perf_counter()
            elapsed_time = end_time - start_time

            update_board_from_csp(board, csp_instance)

            self.board.display_puzzle(board.get_grid().tolist())
            tot_count = np.count_nonzero(board.grid)

            self.puzzle_status.setText("Board status: Solved!")
            self.time_label.setText(f"Time: {elapsed_time:.4f}s")
            self.cells_solved_num.setText(
                f"Cells solved: {tot_count - current_count}")

        else:
            self.puzzle_status.setText("Board status: Impossible to solve!")
            QMessageBox.warning(self, "ERROR", "This puzzle cannot be solved!")

    def _solve_ac3(self, board):
        """
        Solver function for the GUI using AC3

        Args:
            board: sudoku board data
        """

        start_time = time.perf_counter()
        csp_instance = board_to_CSP(board)
        current_count = np.count_nonzero(board.grid)

        if ac3(csp_instance):
            end_time = time.perf_counter()
            elapsed_time = end_time - start_time

            update_board_from_csp(board, csp_instance)
            self.board.display_puzzle(board.get_grid().tolist())

            tot_count = np.count_nonzero(board.grid)
            newly_solved = tot_count-current_count

            self.time_label.setText(f"Time: {elapsed_time:.4f}s")
            self.cells_solved_num.setText(
                f"Cells solved: {newly_solved}")

            if tot_count == 81:
                self.puzzle_status.setText("Board status: Solved!")
                QMessageBox.information(
                    self, "Success", f"AC-3 fully solved the puzzle.")
            elif newly_solved > 0:
                self.puzzle_status.setText("Board status: Partially solved!")
                QMessageBox.information(
                    self, "Partial Solve", f"AC-3 managed to fill {newly_solved} cell(s), but cannot complete the puzzle. Another solver is required to finish it.")
            else:
                self.puzzle_status.setText("Board status: Cannot solve")
                QMessageBox.information(
                    self, "No Progress", f"AC-3 confirmed the board is consistent, but no single values could be deduced.")

        else:
            QMessageBox.warning(self, "ERROR", "This puzzle cannot be solved!")

    def generate_new_puzzle(self):
        """
        Helper function mapped to Generate Button to fill the gui's board.
        """

        self.board.clear_board
        new_grid_data, dataset = get_kaggle_sudoku_puzzle()

        if dataset:
            if new_grid_data is not None:
                self.board.grid = new_grid_data
                self.board.display_puzzle(new_grid_data.tolist())
            else:
                QMessageBox.warning(
                    self, "Error", "Could not load puzzle from dataset.")
        else:
            # new "unbiased" random puzzle generator
            mutator = SudokuMutator()
            new_grid_data = mutator.generate_new_puzzle(target_clues=45)
            self.board.display_puzzle(new_grid_data.tolist())

            # old "biased" method - still worth keeping to test single solution
            # new_grid_data = generate_puzzle()
            # self.board.grid = new_grid_data
            # self.board.display_puzzle(new_grid_data.tolist())

    def _solve_z3(self, board_data):
        """
        Solver function for the GUI using Z3.
        """
        start_time = time.perf_counter()

        solved_board = solve_sudoku_with_z3(board_data)

        end_time = time.perf_counter()
        elapsed_time = end_time - start_time

        if solved_board:
            starting_clues = sum(
                1 for row in board_data for val in row if val != 0)

            self.board.display_puzzle(solved_board)
            self.puzzle_status.setText("Board status: Solved!")
            self.time_label.setText(f"Time: {elapsed_time:.4f}s")
            self.cells_solved_num.setText(
                f"Cells solved: {81 - starting_clues}")
        else:
            self.puzzle_status.setText("Board status: Cannot solve")
            QMessageBox.warning(self, "ERROR", "This puzzle cannot be solved!")
