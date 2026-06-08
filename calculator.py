import tkinter as tk
from tkinter import ttk
import math

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("550x650")
        self.root.resizable(False, False)

        self.expression = tk.StringVar()

        # Display
        display = tk.Entry(
            root,
            textvariable=self.expression,
            font=("Arial", 24),
            justify="right",
            bd=10
        )
        display.grid(row=0, column=0, columnspan=6, padx=10, pady=15, sticky="nsew")

        # Buttons
        buttons = [
            ['C', '(', ')', '/', '√', '←'],
            ['7', '8', '9', '*', '^', '%'],
            ['4', '5', '6', '-', 'sin', 'cos'],
            ['1', '2', '3', '+', 'tan', 'log'],
            ['0', '.', 'π', 'e', 'ln', '='],
            ['x²', 'x³', '!', 'exp', 'abs', '1/x']
        ]

        for r, row in enumerate(buttons, start=1):
            for c, text in enumerate(row):
                ttk.Button(
                    root,
                    text=text,
                    command=lambda t=text: self.on_click(t)
                ).grid(row=r, column=c, padx=4, pady=4, sticky="nsew")

        for i in range(6):
            root.grid_columnconfigure(i, weight=1)

        root.bind("<Return>", lambda e: self.calculate())

    def on_click(self, value):
        current = self.expression.get()

        if value == "C":
            self.expression.set("")

        elif value == "←":
            self.expression.set(current[:-1])

        elif value == "=":
            self.calculate()

        elif value == "π":
            self.expression.set(current + str(math.pi))

        elif value == "e":
            self.expression.set(current + str(math.e))

        elif value == "√":
            self.expression.set(f"sqrt({current})")

        elif value == "x²":
            self.expression.set(f"({current})**2")

        elif value == "x³":
            self.expression.set(f"({current})**3")

        elif value == "!":
            try:
                result = math.factorial(int(float(current)))
                self.expression.set(str(result))
            except:
                self.expression.set("Error")

        elif value == "1/x":
            try:
                result = 1 / float(current)
                self.expression.set(str(result))
            except:
                self.expression.set("Error")

        elif value in ['sin', 'cos', 'tan', 'log', 'ln', 'exp', 'abs']:
            self.apply_function(value)

        elif value == "^":
            self.expression.set(current + "**")

        else:
            self.expression.set(current + value)

    def apply_function(self, func):
        try:
            num = float(self.expression.get())

            functions = {
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "log": math.log10,
                "ln": math.log,
                "exp": math.exp,
                "abs": abs
            }

            result = functions[func](num)
            self.expression.set(str(result))

        except:
            self.expression.set("Error")

    def calculate(self):
        try:
            expr = self.expression.get()

            allowed = {
                "sqrt": math.sqrt,
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "log": math.log10,
                "ln": math.log,
                "exp": math.exp,
                "abs": abs,
                "__builtins__": {}
            }

            result = eval(expr, allowed)
            self.expression.set(str(result))

        except:
            self.expression.set("Error")


if __name__ == "__main__":
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.mainloop()