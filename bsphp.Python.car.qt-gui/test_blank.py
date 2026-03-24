import tkinter as tk
import traceback
from main import CardDemoApp

try:
    app = CardDemoApp()
    app.mainloop()
except Exception as e:
    traceback.print_exc()
