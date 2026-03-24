# -*- coding: utf-8 -*-
"""PySide6 entrypoint.

Keeps the old `python main.py` command working after removing tkinter UI.
"""

from main_pyside6 import main


if __name__ == "__main__":
    main()
