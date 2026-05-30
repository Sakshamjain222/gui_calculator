import tkinter as tk
from tkinter import font
import math

class ScientificCalculator(tk.Tk):
    def __init__(self):
        super().__init__()
        
        self.title("Scientific Calculator")
        self.geometry("400x550")
        self.configure(bg="#2c3e50")
        self.resizable(False, False)
        
        self.expression = ""
        
        # Create a custom font
        self.custom_font = font.Font(family="Segoe UI", size=18)
        self.display_font = font.Font(family="Segoe UI", size=28, weight="bold")
        
        # String variable to update the display
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        
        # Display Entry
        self.display = tk.Entry(self, textvariable=self.display_var, font=self.display_font, 
                                bg="#34495e", fg="#ecf0f1", bd=0, justify="right")
        self.display.grid(row=0, column=0, columnspan=4, ipadx=10, ipady=20, padx=10, pady=15, sticky="we")
        
        self.create_buttons()
        
        # Bind keyboard events
        self.bind("<Return>", lambda event: self.evaluate())
        self.bind("<BackSpace>", lambda event: self.delete_last())
        self.bind("<Escape>", lambda event: self.clear_all())
        self.bind("<Key>", self.handle_keypress)
        
        # Give focus to the window so key bindings work instantly
        self.focus_set()
        
    def handle_keypress(self, event):
        valid_chars = ['0','1','2','3','4','5','6','7','8','9','.','+','-','*','/','^','(',')','%']
        if event.char in valid_chars:
            self.append_to_expression(event.char)
            return "break" # Prevent double entry if the text box somehow gets focus

    def create_buttons(self):
        button_layout = [
            ('C', 'DEL', '°C->°F', '°F->°C'),
            ('sin(', 'cos(', 'tan(', 'sqrt('),
            ('log10(', 'ln(', 'π', '^'),
            ('(', ')', 'e', '/'),
            ('7', '8', '9', '*'),
            ('4', '5', '6', '-'),
            ('1', '2', '3', '+'),
            ('0', '.', '%', '=')
        ]
        
        for row_idx, row in enumerate(button_layout, start=1):
            for col_idx, btn_text in enumerate(row):
                # Dynamic coloring based on button type
                if btn_text in ['C', 'DEL']:
                    bg_color = "#e74c3c" # Red
                    fg_color = "white"
                elif btn_text == '=':
                    bg_color = "#2ecc71" # Green
                    fg_color = "white"
                elif btn_text in ['+', '-', '*', '/', '^', '%']:
                    bg_color = "#f39c12" # Orange
                    fg_color = "white"
                elif btn_text in ['°C->°F', '°F->°C']:
                    bg_color = "#9b59b6" # Purple
                    fg_color = "white"
                elif btn_text in ['sin(', 'cos(', 'tan(', 'log10(', 'ln(', 'sqrt(', 'π', 'e', '(', ')']:
                    bg_color = "#7f8c8d" # Gray
                    fg_color = "white"
                else:
                    bg_color = "#ecf0f1" # White/Light gray
                    fg_color = "#2c3e50" # Dark text
                
                action = lambda x=btn_text: self.on_button_click(x)
                
                btn = tk.Button(self, text=btn_text, font=self.custom_font, 
                                bg=bg_color, fg=fg_color, bd=0, 
                                activebackground="#bdc3c7", 
                                command=action)
                
                btn.grid(row=row_idx, column=col_idx, sticky="nsew", padx=2, pady=2, ipadx=10, ipady=10)

        # Configure row and column weights so they expand evenly
        for i in range(4):
            self.grid_columnconfigure(i, weight=1)
        for i in range(1, 9):
            self.grid_rowconfigure(i, weight=1)

    def on_button_click(self, char):
        if char == 'C':
            self.clear_all()
        elif char == 'DEL':
            self.delete_last()
        elif char == '=':
            self.evaluate()
        elif char == '°C->°F':
            self.convert_temperature(to_f=True)
        elif char == '°F->°C':
            self.convert_temperature(to_f=False)
        else:
            self.append_to_expression(char)

    def convert_temperature(self, to_f):
        self.evaluate()
        current = self.display_var.get()
        if "Error" in current:
            return
            
        try:
            val = float(current)
            if to_f:
                # C to F
                res = (val * 9/5) + 32
            else:
                # F to C
                res = (val - 32) * 5/9
                
            res = round(res, 10)
            if isinstance(res, float) and res.is_integer():
                res = int(res)
            self.display_var.set(str(res))
        except ValueError:
            self.display_var.set("Error: Syntax")

    def clear_all(self):
        self.display_var.set("0")

    def delete_last(self):
        current = self.display_var.get()
        # If there's only one character or an error, reset to 0
        if len(current) <= 1 or current.startswith("Error"):
            self.display_var.set("0")
        else:
            self.display_var.set(current[:-1])

    def append_to_expression(self, char):
        current = self.display_var.get()
        
        # Prevent appending to an error message, or clear initial 0
        if current.startswith("Error") or (current == "0" and char not in ['.', '+', '-', '*', '/', '^', '%']):
            current = ""
            
        self.display_var.set(current + str(char))

    def evaluate(self):
        try:
            expr = self.display_var.get()
            
            # If empty or just 0, do nothing
            if not expr or expr == "0":
                return
                
            # Map nice symbols to python math code
            math_expr = expr.replace('π', 'math.pi')
            math_expr = math_expr.replace('e', 'math.e')
            math_expr = math_expr.replace('^', '**')
            math_expr = math_expr.replace('ln(', 'math.log(')
            math_expr = math_expr.replace('log10(', 'math.log10(')
            math_expr = math_expr.replace('sin(', 'math.sin(')
            math_expr = math_expr.replace('cos(', 'math.cos(')
            math_expr = math_expr.replace('tan(', 'math.tan(')
            math_expr = math_expr.replace('sqrt(', 'math.sqrt(')
            
            # We use eval securely by restricting its environment
            allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
            
            # Evaluate the mathematical expression
            result = eval(math_expr, {"__builtins__": {}}, allowed_names)
            
            # Formatting the result
            result = round(result, 10)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
                
            self.display_var.set(str(result))
            
        except ZeroDivisionError:
            self.display_var.set("Error: Div/0")
        except Exception:
            self.display_var.set("Error: Syntax")

if __name__ == "__main__":
    app = ScientificCalculator()
    app.mainloop()
