"""
Python script to run the GUI component.
"""


import sys
from PySide6.QtWidgets import QApplication, QSplashScreen
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap, QColor, QFont
from gui.simple_gui import SudokuWindow


def launch_app():
    """
    Function to launch the GUI.
    """
    app = QApplication(sys.argv)

    pixmap = QPixmap(600, 300)
    pixmap.fill(QColor("#4169E1"))

    splash_screen = QSplashScreen(pixmap)
    splash_screen.setFont(QFont("Inter", 20, QFont.Weight.Bold))
    splash_screen.showMessage("Sudoku Solver \n Jonathan Martin - Final Year Project",
                              Qt.AlignmentFlag.AlignCenter, Qt.GlobalColor.white)
    splash_screen.show()
    app.processEvents()

    window = SudokuWindow()
    QTimer.singleShot(2000, lambda: (
        window.show(), splash_screen.finish(window)))
    sys.exit(app.exec())


if __name__ == "__main__":
    launch_app()
