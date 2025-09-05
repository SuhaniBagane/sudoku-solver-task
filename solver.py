# solver.py - Backend Sudoku Solver using Backtracking

def is_valid(board, row, col, num):
    """Check if placing num in board[row][col] is valid"""
    # Check row
    for x in range(9):
        if board[row][x] == num:
            return False

    # Check column
    for x in range(9):
        if board[x][col] == num:
            return False

    # Check 3x3 box
    start_row = row - row % 3
    start_col = col - col % 3
    for i in range(3):
        for j in range(3):
            if board[start_row + i][start_col + j] == num:
                return False

    return True


def solve(board):
    """Solve the Sudoku puzzle using backtracking"""
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:  # empty cell
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        if solve(board):
                            return True
                        board[row][col] = 0  # backtrack
                return False
    return True


def find_empty(board):
    """Find an empty cell in the Sudoku board"""
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return row, col
    return None


def get_solution(board):
    """Return a solved copy of the board"""
    import copy
    temp_board = copy.deepcopy(board)
    solve(temp_board)
    return temp_board
