"""
GUI component for my Final year Project.
"""


import numpy as np
import time
import os
from PySide6.QtWidgets import (
    QMainWindow, QLabel, QWidget, QGridLayout, QLineEdit, QPushButton, QHBoxLayout, QMessageBox, QComboBox, QVBoxLayout, QFileDialog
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

button_font = QFont("Inter", 14, QFont.Weight.Bold)

blue_button_theme = """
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
        """

red_button_theme = """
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
        """

green_button_theme = """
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
        """


class SudokuCell(QLineEdit):
    """
    Creates the cells used in the Sudoku puzzle.

    Args:
        QLineEdit: Inherits the properties of the Pyside6.QTWidgets.QLineEdit
    """

    def __init__(self, row, col, size=9):
        """
        Initialise the SudokuCell object.

        Args:
            row (int): the row the cell is placed
            col (int): the column the cell is placed
            size (int): the size of the sudoku puzzle, default=9
        """

        super().__init__()
        self.row = row
        self.col = col
        self.size = size
        self.box_size = int(size ** 0.5)
        cell_dim = 40 if size == 9 else 28
        self.setFixedSize(QSize(cell_dim, cell_dim))
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setMaxLength(2 if size == 16 else 1)
        self.setValidator(QIntValidator(1, size))

        dynamic_font = QFont("Inter", 18 if size ==
                             9 else 12, QFont.Weight.Bold)
        self.setFont(dynamic_font)

        self.setStyleSheet(self.get_cell_style())

    def get_cell_style(self):
        """
        Helper function to set the style for each cell.
        """

        border_top = border_right = border_bottom = border_left = "2px solid #D0D0D0"

        # thickens the border of the cells to mark the puzzle clearly
        if (self.col + 1) % self.box_size == 0 and self.col < self.size - 1:
            border_right = "3px solid #333333"

         # thickens the border of the cells to mark the puzzle clearly
        if (self.row + 1) % self.box_size == 0 and self.row < self.size - 1:
            border_bottom = "3px solid #333333"

        block_row = self.row // self.box_size
        block_col = self.col // self.box_size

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

    def __init__(self, size=9):
        """
        Initialise the SudokuBoardWidget object.

        Args:
            size (int): the size of the sudoku board
        """

        super().__init__()
        self.size = size
        self.cells = {}
        self.init_board_layout()

    def init_board_layout(self):
        """
        Initialise the SudokuBoardWidget layout using the SudokuCell.
        """

        grid_layout = QGridLayout(self)
        grid_layout.setSpacing(0)
        grid_layout.setContentsMargins(0, 0, 0, 0,)

        for row in range(self.size):
            for col in range(self.size):
                cell = SudokuCell(row, col, self.size)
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

        for row in range(self.size):
            for col in range(self.size):
                value = board_data[row][col]
                if value != 0:  # with this condition it will only display the already existing numbers
                    self.cells[(row, col)].setText(str(value))
                else:
                    self.cells[(row, col)].clear()

    def get_puzzle_data(self):
        """
        This function is responsible to get all the values from the current board shown in the GUI to use in the backend.
        """

        # creates an all zero empty grid
        board_data = [[0 for i in range(self.size)] for j in range(self.size)]

        for (row, col), cell in self.cells.items():
            if cell.text().isdigit():
                board_data[row][col] = int(cell.text())

        return board_data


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
        self.setMinimumSize(QSize(600, 600))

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

        self.size_options = QComboBox()
        self.size_options.addItems(["9x9 Puzzle", "16x16 Puzzle"])
        self.size_options.setFixedSize(150, 45)
        self.size_options.currentTextChanged.connect(self.change_grid_size)

        self.solver_options = QComboBox()
        self.solver_options.addItems(["Backtracking", "AC3", "Z3"])
        self.solver_options.setFixedSize(150, 45)

        self.solve_button = QPushButton("Solve")
        self.solve_button.setFont(button_font)
        self.solve_button.setFixedSize(150, 45)
        self.solve_button.setStyleSheet(green_button_theme)

        self.clear_button = QPushButton("Clear")
        self.clear_button.setFont(button_font)
        self.clear_button.setFixedSize(150, 45)
        self.clear_button.setStyleSheet(red_button_theme)

        self.generate_button = QPushButton("Generate")
        self.generate_button.setFont(button_font)
        self.generate_button.setFixedSize(150, 45)
        self.generate_button.setStyleSheet(blue_button_theme)

        self.save_button = QPushButton("Save")
        self.save_button.setFont(button_font)
        self.save_button.setFixedSize(150, 45)
        self.save_button.setStyleSheet(blue_button_theme)

        self.load_button = QPushButton("Load")
        self.load_button.setFont(button_font)
        self.load_button.setFixedSize(150, 45)
        self.load_button.setStyleSheet(blue_button_theme)

        self.clue_label = QLabel("Number of Clues:")
        self.clue_label.setFont(button_font)

        self.clue_input = QLineEdit()
        self.clue_input.setFont(button_font)
        self.clue_input.setFixedSize(60, 45)
        self.clue_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.clue_input.setText("45")

        button_layout.addWidget(self.size_options)
        button_layout.addWidget(self.solver_options)
        button_layout.addWidget(self.solve_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addWidget(self.generate_button)

        second_button_container = QWidget()
        second_layout = QHBoxLayout(second_button_container)
        second_layout.setContentsMargins(0, 0, 0, 0)
        second_layout.setSpacing(15)
        second_layout.addStretch()
        second_layout.addWidget(self.save_button)
        second_layout.addWidget(self.load_button)
        second_layout.addSpacing(40)
        second_layout.addWidget(self.clue_label)
        second_layout.addWidget(self.clue_input)
        second_layout.addStretch()

        self.left_panel = QWidget()
        self.left_layout = QVBoxLayout(self.left_panel)
        self.left_layout.addWidget(
            self.board, alignment=Qt.AlignmentFlag.AlignCenter)
        self.left_layout.addWidget(button_container)
        self.left_layout.addWidget(second_button_container)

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

        self.save_button.clicked.connect(self.save_puzzle)
        self.save_button.clicked.connect(self.reset_metrics)

        self.load_button.clicked.connect(self.load_puzzle)
        self.load_button.clicked.connect(self.reset_metrics)

        self.setCentralWidget(container)

    def change_grid_size(self, text):
        """
        This function will change the GUI's display depending on which puzzle configuration is chosen.

        Args:
            text (str): contents of size_option combo box
        """

        new_size = 16 if "16x16" in text else 9

        self.left_layout.removeWidget(self.board)
        self.board.deleteLater()

        self.board = SudokuBoardWidget(size=new_size)

        self.left_layout.insertWidget(
            0, self.board, alignment=Qt.AlignmentFlag.AlignCenter)

        self.clear_button.clicked.disconnect()
        self.clear_button.clicked.connect(self.board.clear_board)
        self.clear_button.clicked.connect(self.reset_metrics)

        self.reset_metrics()

    def run_solver(self):
        """
        This function is responsible to run the chosen solver using the data from the gui.
        """

        gui_data = self.board.get_puzzle_data()
        backend_board = BackendSudokuBoard(gui_data)
        validator = SudokuValidator()

        if not validator.is_valid(backend_board.get_grid()):
            self.puzzle_status.setText("Board status: Cannot solve")
            QMessageBox.warning(
                self, "ERROR", "This puzzle cannot be solved! There is an already existing duplicate")
            return

        selected_solver = self.solver_options.currentText()
        size = self.board.size

        if selected_solver == "Backtracking":
            self._solve_backtracking_csp(backend_board)
        elif selected_solver == "AC3":
            self._solve_ac3(backend_board)
        elif selected_solver == "Z3":
            self._solve_z3(gui_data, size)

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
        total_cells = self.board.size * self.board.size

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

            if tot_count == total_cells:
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

        self.board.clear_board()
        size = self.board.size
        num_of_cells = size * size

        try:
            input_clues = int(self.clue_input.text())
        except Exception as e:
            QMessageBox.warning(self, "Invalid Clue Count",
                                f"This input is invalid, must be between 1 and {num_of_cells}.")
            return

        if not (1 <= input_clues <= num_of_cells):
            QMessageBox.warning(self, "Invalid Clue Count",
                                f"Clue count must be between 1 and {num_of_cells} for a {size}x{size} puzzle.")
            return

        if size == 16:
            mutator = SudokuMutator(size)
            new_grid_data = mutator.generate_new_puzzle(
                target_clues=input_clues)
            self.board.display_puzzle(new_grid_data.tolist())

        if size == 9:
            mutator = SudokuMutator(size)
            new_grid_data = mutator.generate_new_puzzle(
                target_clues=input_clues)
            self.board.display_puzzle(new_grid_data.tolist())

    def _solve_z3(self, board_data, size):
        """
        Solver function for the GUI using Z3.
        """
        total_cells = self.board.size * self.board.size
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
                f"Cells solved: {total_cells - starting_clues}")
        else:
            self.puzzle_status.setText("Board status: Cannot solve")
            QMessageBox.warning(self, "ERROR", "This puzzle cannot be solved!")

    def save_puzzle(self):
        """
        Save function that will store the current sudoku puzzle visible in a csv format.
        """

        save_dir = "saved_puzzles"
        os.makedirs(save_dir, exist_ok=True)

        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Puzzle", save_dir, "CSV Files (*.csv)"
        )

        if file_path:
            try:
                board_data = self.board.get_puzzle_data()
                with open(file_path, 'w') as f:
                    # Compact way of writing the sudoku puzzle as a comma seperated line
                    f.write(",".join(str(val)
                            for row in board_data for val in row) + "\n")
                QMessageBox.information(
                    self, "Success", "Puzzle saved successfully!")
            except Exception as e:
                QMessageBox.warning(
                    self, "Error", f"Failed to save file:\n{e}")

    def load_puzzle(self):
        """
        Load function that allows the user to use a csv file to display a sudoku puzzle on the GUI.
        Note: If the user tries to load a puzzle while viewing the wrong grid the GUI will automatically detect this and swap to the correct view.
        """

        save_dir = "saved_puzzles"
        os.makedirs(save_dir, exist_ok=True)

        file_path, _ = QFileDialog.getOpenFileName(
            self, "Load Puzzle", save_dir, "CSV Files (*.csv)"
        )

        if file_path:
            try:
                with open(file_path, 'r') as f:
                    values = [int(v) for v in f.read().strip().split(',')]

                if len(values) == 81:
                    loaded_size = 9
                elif len(values) == 256:
                    loaded_size = 16
                else:
                    raise ValueError(
                        f"This GUI can only accept 9x9 or 16x16 puzzle")

                # This reshapes the stored list back into a 2D grid.
                loaded_data = [
                    values[i * loaded_size:(i + 1) * loaded_size]
                    for i in range(loaded_size)
                ]

                # This is responsible to switch the grid size if needed, using the combobox to update the GUI.
                if self.board.size != loaded_size:
                    target_text = "16x16 Puzzle" if loaded_size == 16 else "9x9 Puzzle"
                    self.size_options.setCurrentText(target_text)

                self.board.display_puzzle(loaded_data)

                clue_count = sum(
                    val != 0 for row in loaded_data for val in row)
                self.clue_input.setText(str(clue_count))

                self.reset_metrics()

            except Exception as e:
                QMessageBox.warning(
                    self, "Error", f"Failed to load the chosen file. Please ensure it is formatted correctly.\n{e}")
