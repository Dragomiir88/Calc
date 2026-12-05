import tkinter as tk
from tkinter import messagebox

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор")
        self.expression = ""

        # Поле ввода
        self.input_field = tk.Entry(root, font=("Arial", 18), justify="right")
        self.input_field.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

        # Кнопки
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3),
        ]

        for (text, row, col) in buttons:
            btn = tk.Button(root, text=text, font=("Arial", 14), width=5, height=2,
                            command=lambda t=text: self.on_button_click(t))
            btn.grid(row=row, column=col, padx=5, pady=5)

        # Настройка сетки (чтобы кнопки растягивались)
        for i in range(5):
            root.grid_rowconfigure(i, weight=1)
        for i in range(4):
            root.grid_columnconfigure(i, weight=1)

    def on_button_click(self, char):
        if char == "C":
            self.expression = ""
            self.input_field.delete(0, tk.END)
        elif char == "=":
            try:
                # eval безопасен только в контролируемом локальном GUI-приложении без сетевого ввода
                result = str(eval(self.expression))
                self.input_field.delete(0, tk.END)
                self.input_field.insert(tk.END, result)
                self.expression = result
            except ZeroDivisionError:
                messagebox.showerror("Ошибка", "Деление на ноль!")
                self.clear()
            except Exception:
                messagebox.showerror("Ошибка", "Некорректное выражение")
                self.clear()
        else:
            self.expression += str(char)
            self.input_field.delete(0, tk.END)
            self.input_field.insert(tk.END, self.expression)

    def clear(self):
        self.expression = ""
        self.input_field.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()