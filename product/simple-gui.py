import sys
import random
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QLabel, QWidget, QGridLayout, QLineEdit, QPushButton, QHBoxLayout
)
from PySide6.QtGui import QFont, QIntValidator
from PySide6.QtCore import Qt, QSize 

font = QFont("Inter", 18, QFont.Weight.Bold)
solve_font = QFont("Inter", 14, QFont.Weight.Bold)

class SudokuCell(QLineEdit):
    def __init__(self, row, col):
        super().__init__()
        self.row = row
        self.col = col
        self.setFixedSize(QSize(40,40))
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setMaxLength(1)
        self.setFont(font)
        self.setValidator(QIntValidator(1,9))

        self.setStyleSheet(self.get_cell_style())
    
    def get_cell_style(self):
        border_top = "2px solid #D0D0D0"
        border_right = "2px solid #D0D0D0"
        border_bottom = "2px solid #D0D0D0"
        border_left = "2px solid #D0D0D0"
        
        if self.col in (2, 5):
            border_right = "3px solid #333333"
            
        if self.row in (2, 5):
            border_bottom = "3px solid #333333"

        block_row = self.row // 3
        block_col = self.col // 3

        if (block_row + block_col) % 2 == 0:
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

class SudokuBoard(QWidget):
    def __init__(self):
        super().__init__()
        self.cells = {}
        self.init_board_layout()

    def init_board_layout(self):
        grid_layout = QGridLayout(self)
        grid_layout.setSpacing(0)
        grid_layout.setContentsMargins(0, 0, 0, 0,)

        for row in range(9):
            for col in range(9):
                cell = SudokuCell(row, col)
                grid_layout.addWidget(cell, row, col)
                self.cells[(row, col)] = cell # store the references to the cells (later needed to add solutions/let solvers work)

        self.setLayout(grid_layout)

    def clear_board(self):
        for cell in self.cells.values():
            cell.clear()

    def generate_random_numbers(self): #self.cells[y,x].setText("Z")
        self.clear_board()
        for cell in self.cells.values():
            if random.random() < 0.25: # each cell has a 25% chance of being set a number
                cell.setText(f"{random.randint(1,9)}")

class SudokuWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sudoku GUI")
        self.setMinimumSize(QSize(500,500))
        
        self.board = SudokuBoard()
        
        container = QWidget()
        main_layout = QGridLayout(container)
        main_layout.setSpacing(20)
        main_layout.addWidget(self.board, 0, 0, alignment=Qt.AlignmentFlag.AlignCenter)
        
        button_container = QWidget()
        button_layout = QHBoxLayout(button_container)
        button_layout.setContentsMargins(0,0,0,0)
        button_layout.setSpacing(15)

        self.solve_button = QPushButton("Solve")
        self.solve_button.setFont(solve_font)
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
        self.clear_button.setFont(solve_font)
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
        self.generate_button.setFont(solve_font)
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

        button_layout.addWidget(self.solve_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addWidget(self.generate_button)

        main_layout.addWidget(button_container, 1, 0, alignment=Qt.AlignmentFlag.AlignCenter)

        self.clear_button.clicked.connect(self.board.clear_board)
        self.generate_button.clicked.connect(self.board.generate_random_numbers)

        self.setCentralWidget(container)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SudokuWindow()
    window.show()
    sys.exit(app.exec())
