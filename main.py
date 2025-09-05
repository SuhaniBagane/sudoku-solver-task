# SDT_SD_3 - Sudoku Solver (Backend)

from typing import List, Optional, Tuple

Board = List[List[int]]

def find_empty(board: Board) -> Optional[Tuple[int, int]]:
    """Return (row, col) of the next empty cell (0), or None if full."""
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None

def is_valid(board: Board, row: int, col: int, num: int) -> bool:
    """Check if placing num at (row, col) is valid."""
    # Row
    if any(board[row][x] == num for x in range(9)):
        return False
    # Column
    if any(board[x][col] == num for x in range(9)):
        return False
    # 3x3 box
    sr, sc = 3 * (row // 3), 3 * (col // 3)
    for r in range(sr, sr + 3):
        for c in range(sc, sc + 3):
            if board[r][c] == num:
                return False
    return True

def solve(board: Board) -> bool:
    """Classic backtracking solver. Mutates board in place. Returns True if solved."""
    empty = find_empty(board)
    if not empty:
        return True
    r, c = empty
    for num in range(1, 10):
        if is_valid(board, r, c, num):
            board[r][c] = num
            if solve(board):
                return True
            board[r][c] = 0
    return False

def is_initial_board_valid(board: Board) -> bool:
    """Ensure the starting numbers don't conflict."""
    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val != 0:
                board[r][c] = 0
                ok = is_valid(board, r, c, val)
                board[r][c] = val
                if not ok:
                    return False
    return True
