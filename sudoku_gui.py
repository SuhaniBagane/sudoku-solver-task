import tkinter as tk
from tkinter import messagebox
import time
import solver  # Import your solver backend

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Interactive Sudoku Solver 🧩")
        self.entries = [[None for _ in range(9)] for _ in range(9)]
        self.create_grid()
        self.create_buttons()
        self.create_pet_guide()

    def create_grid(self):
        frame = tk.Frame(self.root)
        frame.pack()

        for row in range(9):
            for col in range(9):
                entry = tk.Entry(frame, width=3, font=('Arial', 18), justify="center", borderwidth=2, relief="solid")
                entry.grid(row=row, column=col, padx=2, pady=2)

                if (row // 3 + col // 3) % 2 == 0:
                    entry.configure(bg="#f0f0f0")
                else:
                    entry.configure(bg="#ffffff")

                self.entries[row][col] = entry

    def create_buttons(self):
        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Button(frame, text="Solve", command=self.solve).grid(row=0, column=0, padx=10)
        tk.Button(frame, text="Step Solve", command=self.step_solve).grid(row=0, column=1, padx=10)
        tk.Button(frame, text="Hint", command=self.give_hint).grid(row=0, column=2, padx=10)
        tk.Button(frame, text="Clear", command=self.clear_grid).grid(row=0, column=3, padx=10)

    def create_pet_guide(self):
        self.pet_label = tk.Label(self.root, text="🐱 Hi! I'm Sudoku Cat. Enter numbers & I'll help!", font=("Arial", 12), fg="blue")
        self.pet_label.pack(pady=5)

    def get_grid(self):
        grid = []
        for row in range(9):
            current_row = []
            for col in range(9):
                val = self.entries[row][col].get()
                current_row.append(int(val) if val.isdigit() else 0)
            grid.append(current_row)
        return grid

    def fill_grid(self, grid):
        for row in range(9):
            for col in range(9):
                if grid[row][col] != 0:
                    self.entries[row][col].delete(0, tk.END)
                    self.entries[row][col].insert(0, str(grid[row][col]))
                    self.entries[row][col].config(fg="green")
                else:
                    self.entries[row][col].delete(0, tk.END)

    def solve(self):
        grid = self.get_grid()
        if solver.solve(grid):
            self.fill_grid(grid)
            self.pet_label.config(text="🐱 Yay! Sudoku solved!")
        else:
            messagebox.showerror("Error", "No solution exists.")

    def step_solve(self):
        grid = self.get_grid()

        def animate():
            if solver.solve(grid):
                for row in range(9):
                    for col in range(9):
                        if self.entries[row][col].get() == "":
                            self.entries[row][col].insert(0, str(grid[row][col]))
                            self.entries[row][col].config(fg="purple")
                            self.root.update()
                            time.sleep(0.05)
                self.pet_label.config(text="🐱 Step by step complete!")
            else:
                messagebox.showerror("Error", "No solution exists.")

        self.root.after(100, animate)

    def give_hint(self):
        grid = self.get_grid()
        for row in range(9):
            for col in range(9):
                if grid[row][col] == 0:
                    for num in range(1, 10):
                        if solver.is_valid(grid, num, (row, col)):
                            grid[row][col] = num
                            self.entries[row][col].insert(0, str(num))
                            self.entries[row][col].config(fg="red")
                            self.pet_label.config(text=f"🐱 Hint: Try placing {num} at ({row+1}, {col+1})!")
                            return

    def clear_grid(self):
        for row in range(9):
            for col in range(9):
                self.entries[row][col].delete(0, tk.END)
        self.pet_label.config(text="🐱 Grid cleared! Start fresh.")

if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()
