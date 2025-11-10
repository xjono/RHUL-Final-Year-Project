import sys
import numpy as np
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QLabel, QWidget, QGridLayout, QLineEdit
)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt, QSize 

font = QFont("Inter", 18, QFont.Weight.Bold)

class SudokuBoard(QWidget):
    def __init__(self):
        super().__init__()
        self.cells = np.empty((9,9), dtype=object)
        self.init_board()
    
    def init_board(self):
        
        grid_layout = QGridLayout(self)
        grid_layout.setSpacing(0)
        
        cell_style_base = "QLineEdit { \
            font-size: 18pt; \
            font-weight: bold; \
            text-align: center; \
            border: 1px solid #C0C0C0; \
            padding: 5px; \
            height: 35px; \
            width: 35px; \
        }"
        self.setStyleSheet(cell_style_base)

        for row in range(9):
            for col in range(9):
                cell = QLineEdit()
                cell.setAlignment(Qt.AlignmentFlag.AlignCenter)
                cell.setMaxLength(1)
                grid_layout.addWidget(cell, row, col)
                self.cells[row, col] = cell



class SudokuWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sudoku GUI")
        self.setMinimumSize(QSize(300,300))
        self.board = SudokuBoard()
        container = QWidget()
        container_layout = QGridLayout(container)
        container_layout.addWidget(self.board, 0, 0, alignment=Qt.AlignmentFlag.AlignCenter)
        self.setCentralWidget(container)

        #test_label = QLabel("sudoku!")
        #test_label.setFont(font)
        #test_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        #test_label.setStyleSheet("color: #000000;")
        #self.setCentralWidget(test_label)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SudokuWindow()
    window.show()
    sys.exit(app.exec())
