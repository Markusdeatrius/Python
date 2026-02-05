from tkinter import *
from tkinter import ttk
from basic_calc import BaseCalculator
from science_calc import ScientificCalculator
from complex_calc import ComplexCalculator

window = Tk()
window.geometry('700x900')

notebook = ttk.Notebook(window)
notebook.pack(expand=True, fill='both')

tab1 = BaseCalculator(notebook)
tab2 = ScientificCalculator(notebook)
tab3 = ComplexCalculator(notebook)

notebook.add(tab1, text="Základni")
notebook.add(tab2, text="Vědecka")
notebook.add(tab3, text="Complexni")

window.mainloop()
