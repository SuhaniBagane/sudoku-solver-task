# SDT_SD_3 - Sudoku Solver (GUI - Stage 1: instant solve)

import tkinter as tk
from tkinter import messagebox
from main import solve, is_initial_board_valid

# A good sample puzzle (0 = blank)
SAMPLE_PUZZLE = [
    [5,3,0, 0,7,0, 0,0,0],
    [6,0,0, 1,9,5, 0,0,0],
    [0,9,8, 0,0,0, 0,6,0],

    [8,0,0, 0,6,0, 0,0,3],
    [4,0,0, 8,0,3, 0,0,1],
    [7,0,0, 0,2,0, 0,0,6],

    [0,6,0, 0,0,0, 2,8,0],
    [0,0,0, 4,1,9, 0,0,5],
    [0,0,0, 0,8,0, 0,7,9],
]

class SudokuGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Task 3 — Sudoku Solver (Stage 1)")
        self.configure(bg="#f5f5f5")
        self.resizable(False, False)

        self.cells = [[None for _ in range(9)] for _ in range(9)]

        # Container frame so we can add thicker 3x3 borders via padding
        grid_frame = tk.Frame(self, bg="#f5f5f5")
        grid_frame.pack(padx=10, pady=10)

        # Validation: only allow blank or digits 1–9
        vcmd = (self.register(self._validate_digit), "%P")

        for r in range(9):
            for c in range(9):
                pad_x = (2, 2)
                pad_y = (2, 2)
                # extra padding every 3 cells to hint 3x3 boxes
                if c in (3, 6):
                    pad_x = (8, 2)
                if r in (3, 6):
                    pad_y = (8, 2)

                e = tk.Entry(
                    grid_frame,
                    width=2,
                    justify="center",
                    font=("Segoe UI", 16, "bold"),
                    validate="key",
                    validatecommand=vcmd,
                )
                e.grid(row=r, column=c, padx=pad_x, pady=pad_y, ipady=6)
                self.cells[r][c] = e

        # Buttons row
        btns = tk.Frame(self, bg="#f5f5f5")
        btns.pack(pady=(0, 10))

        tk.Button(btns, text="Load Sample", command=self.load_sample, width=12)\
            .grid(row=0, column=0, padx=6, pady=6)
        tk.Button(btns, text="Solve", command=self.solve_now, width=12, bg="#4CAF50", fg="white")\
            .grid(row=0, column=1, padx=6, pady=6)
        tk.Button(btns, text="Clear", command=self.clear_all, width=12, bg="#f44336", fg="white")\
            .grid(row=0, column=2, padx=6, pady=6)

        # Status label (small, non-intrusive)
        self.status = tk.Label(self, text="Tip: Click 'Load Sample' then 'Solve'.",
                               bg="#f5f5f5", fg="#555", font=("Segoe UI", 10, "italic"))
        self.status.pack(pady=(0, 8))

    # ---------- helpers ----------
    def _validate_digit(self, text: str) -> bool:
        """Allow empty, or 1–9 only."""
        if text == "":
            return True
        return text.isdigit() and 1 <= int(text) <= 9

    def _read_board(self):
        board = []
        for r in range(9):
            row = []
            for c in range(9):
                val = self.cells[r][c].get().strip()
                row.append(int(val) if val.isdigit() else 0)
            board.append(row)
        return board

    def _set_board(self, board):
        for r in range(9):
            for c in range(9):
                self.cells[r][c].delete(0, tk.END)
                self.cells[r][c].insert(0, "" if board[r][c] == 0 else str(board[r][c]))

    def _highlight_changes(self, before, after):
        """Light green for cells the solver filled; reset others to white."""
        for r in range(9):
            for c in range(9):
                if before[r][c] == 0 and after[r][c] != 0:
                    self.cells[r][c].configure(bg="#d8f5d1")  # solved here
                else:
                    self.cells[r][c].configure(bg="white")

    # ---------- actions ----------
    def load_sample(self):
        self._set_board(SAMPLE_PUZZLE)
        self.status.config(text="Sample loaded. Press 'Solve' to fill it.")

    def clear_all(self):
        for r in range(9):
            for c in range(9):
                self.cells[r][c].delete(0, tk.END)
                self.cells[r][c].configure(bg="white")
        self.status.config(text="Cleared. Enter digits 1–9; leave blanks empty.")

    def solve_now(self):
        before = self._read_board()
        # Validate starting grid (no conflicts)
        if not is_initial_board_valid([row[:] for row in before]):
            messagebox.showerror("Invalid Board",
                                 "The starting numbers conflict. Please fix and try again.")
            return

        board = [row[:] for row in before]  # copy
        ok = solve(board)
        if not ok:
            messagebox.showerror("Unsolvable", "This Sudoku cannot be solved.")
            return

        self._set_board(board)
        self._highlight_changes(before, board)
        self.status.config(text="Solved instantly. Next: we can add step-by-step animation!")

if __name__ == "__main__":
    app = SudokuGUI()
    app.mainloop()
