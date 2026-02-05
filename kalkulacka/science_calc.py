from basic_calc import BaseCalculator
from tkinter import *
import math

class ScientificCalculator(BaseCalculator):
    def __init__(self, master):
        super().__init__(master)

        scientific = [
            ["sin","cos","tan","sqrt"],
            ["pi","e","^2","^3"]
        ]

        base_rows = 5
        for r, row in enumerate(scientific):
            for c, item in enumerate(row):
                Button(self, text=item, height=4, width=5, command=lambda v=item: self.scientific(v)).grid(row=base_rows+r, column=c)

    def scientific(self, func):
        try:
            expr = self.display.get()
            x = float(eval(expr)) if expr else 0

            if func == "sin":
                result = math.sin(math.radians(x))
            elif func == "cos":
                result = math.cos(math.radians(x))
            elif func == "tan":
                result = math.tan(math.radians(x))
            elif func == "sqrt":
                result = math.sqrt(x)
            elif func == "pi":
                result = math.pi
            elif func == "e":
                result = math.e
            elif func == "^2":
                result = x**2
            elif func == "^3":
                result = x**3
            else:
                result = "Error"

            self.display.set(result)
        except:
            self.display.set("Error")
