import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QLabel
)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt, QSize 

font = QFont("Inter", 18, QFont.Weight.Bold)

class SudokuWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sudoku GUI")
        self.setMinimumSize(QSize(300,300))
        
        style_sheet = """
            QMainWindow {
                background-color: #6DC782; /* Light mint green */
            }
        """
        self.setStyleSheet(style_sheet)
        
        test_label = QLabel("sudoku!")
        test_label.setFont(font)
        test_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        test_label.setStyleSheet("color: #000000;")
        self.setCentralWidget(test_label)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SudokuWindow()
    window.show()
    sys.exit(app.exec())
