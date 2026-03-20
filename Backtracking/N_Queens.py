"""
N-Queens Problem Solver using Backtracking Algorithm

This function solves the classic N-Queens problem where N queens must be placed 
on an NxN chessboard such that no two queens attack each other.
A queen can attack another queen if they share the same row, column, or diagonal.

Time Complexity: O(N!) - explores all possible placements
Space Complexity: O(N^2) - for the board representation
"""

def solveNQueens(n):
    """
    Solve the N-Queens problem and return all valid solutions.
    
    Args:
        n (int): The size of the chessboard (NxN grid with N queens to place)
    
    Returns:
        list: A list of solutions, where each solution is a list of strings 
              representing the board configuration with 'Q' for queens and '.' for empty cells
    """
    
    def is_safe(board, row, col):
        """
        Check if placing a queen at position (row, col) is safe from attack.
        
        A position is safe if:
        1. No queen exists in the same column (above current row)
        2. No queen exists in the upper-left diagonal
        3. No queen exists in the upper-right diagonal
        
        Args:
            board (list): The current board state
            row (int): Row index where we want to place the queen
            col (int): Column index where we want to place the queen
        
        Returns:
            bool: True if position is safe, False otherwise
        """
        
        # Check if there is a queen in the same column (above current row)
        for i in range(row):
            if board[i][col] == 'Q':
                return False
        
        # Check upper-left diagonal: move up-left (row decrements, col decrements)
        i, j = row - 1, col - 1
        while i >= 0 and j >= 0:
            if board[i][j] == 'Q':
                return False
            i -= 1
            j -= 1
        
        # Check upper-right diagonal: move up-right (row decrements, col increments)
        i, j = row - 1, col + 1
        while i >= 0 and j < n:
            if board[i][j] == 'Q':
                return False
            i -= 1
            j += 1
        
        # If no queens are attacking this position, it's safe to place a queen here
        return True
    
    def backtrack(row):
        """
        Recursive backtracking function to place queens row by row.
        
        This function tries to place a queen in each column of the current row.
        If a valid placement is found, it recursively tries to place queens in the next row.
        If no valid placement is found, it backtracks to the previous row.
        
        Args:
            row (int): The current row where we're trying to place a queen
        """
        
        # Base case: all queens have been placed successfully
        if row == n:
            # Convert the current board configuration to string format and add to results
            solution = []
            for r in board:
                solution.append("".join(r))  # Join row elements into a single string
            result.append(solution)  # Add this valid solution to the results list
            return
        
        # Try placing a queen in each column of the current row
        for col in range(n):
            if is_safe(board, row, col):
                # Place a queen at this position
                board[row][col] = 'Q'
                # Recursively try to place queens in the next row
                backtrack(row + 1)
                # Backtrack: remove the queen to try other positions (undo the placement)
                board[row][col] = '.'
    
    # Initialize result list to store all valid solutions
    result = []
    # Initialize the board with empty cells (represented by '.')
    board = [['.' for _ in range(n)] for _ in range(n)]
    # Start the backtracking process from row 0
    backtrack(0)
    # Return all valid solutions found
    return result
# ============================================================================
# Example usage: Solve the 4-Queens problem
# ============================================================================

# Define the board size (4 queens on a 4x4 board)
n = 4

# Solve the N-Queens problem and get all valid solutions
solutions = solveNQueens(n)

# Print all solutions as a list of lists (full matrix representation)
print("All solutions for", n, "-Queens problem:")
print(solutions)

# Print each solution individually for better readability
print("\nSolutions (one per line):")
for solution in solutions:
    print(solution)


            
