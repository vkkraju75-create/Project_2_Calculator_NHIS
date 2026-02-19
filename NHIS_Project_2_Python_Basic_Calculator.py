import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("NHIS Project 2 Basic Python Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)

        #------------------------------------------------
        # Configure columns to have equal weight
        #------------------------------------------------

        for i in range(4):
            self.root.columnconfigure(i, weight=1)

        self.equation = ""
        self.create_display()
        self.create_buttons()

        #------------------------------------------------
        # Keyboard bindings
        #------------------------------------------------

        self.root.bind("<Escape>", lambda e: self.root.destroy())
        self.root.bind("<BackSpace>", lambda e: self.backspace())

    def create_display(self):
        self.display = tk.Entry(
            self.root,
            font=('Arial', 20),
            borderwidth=5,
            relief=tk.RIDGE,
            justify='right'
        )
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=20, ipady=10, sticky="nsew")

    def button_click(self, value):
        self.equation += str(value)
        self.display.delete(0, tk.END)
        self.display.insert(0, self.equation)

    def calculate(self):
        try:
            result = eval(self.equation)
            self.display.delete(0, tk.END)
            self.display.insert(0, result)
            self.equation = str(result)
        except Exception:
            self.display.delete(0, tk.END)
            self.display.insert(0, "Error")
            self.equation = ""

    def clear(self):
        self.equation = ""
        self.display.delete(0, tk.END)

    def backspace(self):
        self.equation = self.equation[:-1]
        self.display.delete(0, tk.END)
        self.display.insert(0, self.equation)

    def create_buttons(self):
        
        #------------------------------------------------
        # Regular buttons (4 columns)
        #------------------------------------------------

        buttons = [
            ['7', '8', '9', '+'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '*'],
            ['Clear', '0', '=', '/'],
        ]

        for i, row in enumerate(buttons):
            for j, text in enumerate(row):
                if text == '=':
                    cmd = self.calculate
                elif text == 'Clear':
                    cmd = self.clear
                else:
                    cmd = lambda x=text: self.button_click(x)

                btn = tk.Button(
                    self.root,
                    text=text,
                    font=('Arial', 18),
                    height=2,
                    command=cmd
                )
                btn.grid(row=i+1, column=j, padx=5, pady=5, sticky="nsew")

        #------------------------------------------------
        # Backspace button - spans all 4 columns
        #------------------------------------------------

        backspace_btn = tk.Button(
            self.root,
            text='⌫ Backspace',
            font=('Arial', 18),
            height=2,
            command=self.backspace
        )
        backspace_btn.grid(row=5, column=0, columnspan=4, padx=10, pady=5, sticky="nsew")

        #------------------------------------------------
        # Exit button - spans all 4 columns
        #------------------------------------------------
        
        exit_btn = tk.Button(
            self.root,
            text='Exit',
            font=('Arial', 18),
            height=2,
            command=self.root.destroy
        )
        exit_btn.grid(row=6, column=0, columnspan=4, padx=10, pady=5, sticky="nsew")

if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()