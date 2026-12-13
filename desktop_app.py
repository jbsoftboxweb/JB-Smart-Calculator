
import tkinter as tk
from tkinter import messagebox
from calculator_core import calculate, format_result


class JBSmartCalculator:

    def __init__(self, root):

        self.root = root
        self.root.title("JB Smart Calculator")
        self.root.geometry("380x570")
        self.root.minsize(320, 500)
        self.root.configure(bg="#101827")

        self.expression = tk.StringVar()
        self.history = []

        self.create_interface()

    def create_interface(self):

        tk.Label(
            self.root,
            text="JB SOFTBOX",
            font=("Arial", 13, "bold"),
            fg="#38BDF8",
            bg="#101827"
        ).pack(pady=(18, 2))

        tk.Label(
            self.root,
            text="SMART CALCULATOR",
            font=("Arial", 19, "bold"),
            fg="white",
            bg="#101827"
        ).pack(pady=5)

        self.display = tk.Entry(
            self.root,
            textvariable=self.expression,
            font=("Arial", 25),
            justify="right",
            bg="#1E293B",
            fg="white",
            insertbackground="white",
            relief="flat"
        )

        self.display.pack(
            fill="x", padx=18, pady=20, ipady=15
        )

        buttons = [
            ["C", "DEL", "(", ")"],
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "%", "+"],
            ["**", "HISTORY", "="]
        ]

        container = tk.Frame(self.root, bg="#101827")
        container.pack(fill="both", expand=True, padx=12)

        for r, row in enumerate(buttons):

            for c, value in enumerate(row):

                color = "#334155"

                if value in ["+", "-", "*", "/", "%", "**"]:
                    color = "#075985"

                elif value == "=":
                    color = "#0284C7"

                elif value in ["C", "DEL"]:
                    color = "#9F1239"

                tk.Button(
                    container,
                    text=value,
                    font=("Arial", 14, "bold"),
                    bg=color,
                    fg="white",
                    activebackground="#0EA5E9",
                    activeforeground="white",
                    relief="flat",
                    command=lambda v=value: self.press(v)
                ).grid(
                    row=r,
                    column=c,
                    sticky="nsew",
                    padx=4,
                    pady=4
                )

            for c in range(4):
                container.grid_columnconfigure(c, weight=1)

            container.grid_rowconfigure(r, weight=1)

        tk.Label(
            self.root,
            text="© JB Softbox | All rights reserved",
            font=("Arial", 9),
            fg="#94A3B8",
            bg="#101827"
        ).pack(pady=12)

        self.root.bind(
            "<Return>",
            lambda event: self.press("=")
        )

        self.root.bind(
            "<Escape>",
            lambda event: self.press("C")
        )

    def press(self, value):

        current = self.expression.get()

        if value == "C":
            self.expression.set("")

        elif value == "DEL":
            self.expression.set(current[:-1])

        elif value == "HISTORY":

            if self.history:
                messagebox.showinfo(
                    "History",
                    "\n".join(self.history[-10:])
                )
            else:
                messagebox.showinfo(
                    "History",
                    "No calculations yet."
                )

        elif value == "=":

            try:
                result = calculate(current)
                formatted = format_result(result)

                self.history.append(
                    f"{current} = {formatted}"
                )

                self.expression.set(formatted)

            except Exception as error:
                messagebox.showerror(
                    "Calculation Error",
                    str(error)
                )

        else:
            self.expression.set(current + value)


if __name__ == "__main__":

    root = tk.Tk()
    app = JBSmartCalculator(root)
    root.mainloop()
