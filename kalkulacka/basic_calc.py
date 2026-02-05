from tkinter import *
import math

class BaseCalculator(Frame):
    def __init__(self, master):
        super().__init__(master)
        self.display = StringVar()
        entry = Entry(self, textvariable=self.display)
        entry.grid(row=0, column=0, columnspan=5, ipadx=50, ipady=10)

        layout = [
            [1,2,3,"+","⌫"],
            [4,5,6,"-","("],
            [7,8,9,"/", ")"],
            [0,".","=","*","i"],
        ]

        for r, row in enumerate(layout):
            for c, item in enumerate(row):
                if item == "⌫":
                    cmd = self.clear
                elif item == "=":
                    cmd = self.equal
                else:
                    cmd = lambda v=item: self.clicked(v)
                Button(self, text=item, height=4, width=5, command=cmd).grid(row=r+1, column=c)

    def clicked(self, value):
        self.display.set(self.display.get() + str(value))

    def equal(self):
        try:
            result = eval(self.display.get())
            self.display.set(result)
        except:
            self.display.set("Error")

    def clear(self):
        self.display.set("")
