def print_grid(grid):
    for row in grid:
        print(" ".join(str(num) if num != 0 else '.' for num in row))

def is_safe(grid, row, col, num):
    for x in range(9):
        if grid[row][x] == num or grid[x][col] == num:
            return False
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if grid[i + start_row][j + start_col] == num:
                return False
    return True

def solve_sudoku(grid):
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                for num in range(1, 10):
                    if is_safe(grid, row, col, num):
                        grid[row][col] = num
                        if solve_sudoku(grid):
                            return True
                        grid[row][col] = 0
                return False
    return True

# Function to take Sudoku grid input from user
def input_sudoku_grid():
    grid = []
    print("Enter the Sudoku puzzle row by row.")
    print("Use space between numbers. Enter 0 for empty cells.")
    for i in range(9):
        while True:
            try:
                row = list(map(int, input(f"Row {i+1}: ").strip().split()))
                if len(row) != 9:
                    print("Each row must have exactly 9 numbers.")
                    continue
                grid.append(row)
                break
            except ValueError:
                print("Invalid input. Please enter numbers only.")
    return grid

# Main Program
sudoku_grid = input_sudoku_grid()

print("\nOriginal Sudoku Puzzle:")
print_grid(sudoku_grid)

if solve_sudoku(sudoku_grid):
    print("\nSolved Sudoku Puzzle:")
    print_grid(sudoku_grid)
else:
    print("No solution exists!")
