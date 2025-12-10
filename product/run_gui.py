"""
Python script to run the GUI component.
"""


import sys
from PySide6.QtWidgets import QApplication
from gui.simple_gui import SudokuWindow


def launch_app():
    """
    Function to launch the GUI.
    """
    app = QApplication(sys.argv)
    window = SudokuWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    launch_app()
