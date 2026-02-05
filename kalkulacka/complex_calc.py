from tkinter import *
from basic_calc import BaseCalculator
from complex_n import ComplexNumber as CN
import re

def replace_i(expression):
    expression = re.sub(r"(\d+(\.\d+)?)i", r"CN(0,\1)", expression)
    expression = re.sub(r"\bi\b", r"CN(0,1)", expression)
    return expression


class ComplexCalculator(BaseCalculator):
    def __init__(self, master):
        super().__init__(master)


    def equal(self):
        try:
            expr = self.display.get()
            expr = replace_i(expr)

            result = eval(expr, {
                "CN": CN,
                "__builtins__": {}
            })

            self.display.set(result)
        except:
            self.display.set("Error")
