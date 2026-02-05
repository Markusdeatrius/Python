from tkinter import *

class BaseLayout():
    def __init__(self, window, on_close):
        self.window = window
        self.on_close = on_close