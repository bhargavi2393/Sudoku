import random
import copy

def generate_sudoku_game():
    def is_valid(board, row, col, num):
        for i in range(9):
            if board[row][i] == num or board[i][col] == num:
                return False
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                if board[i][j] == num:
                    return False
        return True

    def solve(board):
        empty_cell = find_empty_cell(board)
        if not empty_cell:
            return True
        row, col = empty_cell
        for num in range(1, 10):
            if is_valid(board, row, col, num):
                board[row][col] = num
                if solve(board):
                    return True
                board[row][col] = 0
        return False

    def find_empty_cell(board):
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    return (i, j)
        return None

    def remove_numbers(board, num_to_remove):
        cells = [(i, j) for i in range(9) for j in range(9)]
        random.shuffle(cells)
        for i, j in cells:
            temp = board[i][j]
            board[i][j] = 0
            if not has_unique_solution(copy.deepcopy(board)):
                board[i][j] = temp
            else:
                num_to_remove -= 1
                if num_to_remove == 0:
                    return

    def has_unique_solution(board):
        return solve(board)

    # Generate a solved Sudoku board
    board = [[0 for _ in range(9)] for _ in range(9)]
    global temp
    temp = solve(board)

    # Remove numbers to create the game
    num_to_remove = random.randint(40, 50)  # Adjust the range as desired
    remove_numbers(board, num_to_remove)

    return board

sudoku_game = generate_sudoku_game()
for row in sudoku_game:
    print(row)

