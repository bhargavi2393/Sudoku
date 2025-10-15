import random
import itertools

def is_valid_move(board, row, col, num):
    # Check if the number is already in the row
    if num in board[row]:
        return False
    
    # Check if the number is already in the column
    if num in [board[i][col] for i in range(9)]:
        return False
    
    # Check if the number is already in the 3x3 subgrid
    subgrid_row, subgrid_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(subgrid_row, subgrid_row + 3):
        for j in range(subgrid_col, subgrid_col + 3):
            if board[i][j] == num:
                return False
    
    return True

def solve_sudoku(board):
    empty_cell = find_empty_cell(board)
    if not empty_cell:
        return True
    
    row, col = empty_cell
    for i in range(1, 10):
        num=random.randint(1,9)
        if is_valid_move(board, row, col, num):
            board[row][col] = num
            if solve_sudoku(board):
                return True
            board[row][col] = 0
    
    return False

def find_empty_cell(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None

def generate_sudoku():
    global board
    board = [[0 for _ in range(9)] for _ in range(9)]
    solve_sudoku(board)
    
    # Remove some numbers from the solved board to create a puzzle
    puzzle = [[board[i][j] for j in range(9)] for i in range(9)]
    empty_cells = random.sample(range(81), 30)  # Remove 45 numbers from the board
    for idx in empty_cells:
        row, col = idx // 9, idx % 9
        puzzle[row][col] = 0
    
    return puzzle

def print_sudoku(board):
    for row in board:
        print(" ".join(map(str, row)))

#if __name__ == "__main__":
puzzlel = generate_sudoku()
#print(puzzle)
#print_sudoku(puzzle)

puzzleh = list(itertools.chain(*puzzlel))
solutionh = list(itertools.chain(*board))
