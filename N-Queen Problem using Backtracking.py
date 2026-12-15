
# Python3 program to solve N Queen Problem using backtracking

N=4

def printSolution(board):
  for i in range(N):
    for j in range(N):
       print(board[i][j], end=" ")
    print()
  print() # extra line for better readability


# A utility function to check if a queen can
# be placed on board[row][col]

def isSafe(board, row, col):
  # Check this row on left side
  for i in range(col):
    if board[row][i] == 1:
       return False

  # Check upper diagonal on left side
  for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
    if board[i][j] == 1:
       return False

  # Check lower diagonal on left side
  for i, j in zip(range(row, N, 1), range(col, -1, -1)):
    if board[i][j] == 1:
       return False

  return True


def solveNQUtil(board, col):
  # base case: If all queens are placed then return true
  if col >= N:
    return True

  # Consider this column and try placing this queen in all rows one by one
  for i in range(N):
    if isSafe(board, i, col):
       # Place this queen in board[i][col]
       board[i][col] = 1

       # recur to place rest of the queens
       if solveNQUtil(board, col + 1):
         return True

       # If placing queen in board[i][col] doesn't lead to a solution,
       # then remove queen (backtrack)
       board[i][col] = 0

  # If the queen cannot be placed in any row in this column col then return false
  return False


# This function solves the N Queen problem using Backtracking.

def solveNQ():
  board = [[0, 0, 0, 0],
       [0, 0, 0, 0],
       [0, 0, 0, 0],
       [0, 0, 0, 0]]

  if not solveNQUtil(board, 0):
    print("Solution does not exist")
    return False

  printSolution(board)
  return True


# Driver code
if __name__ == "__main__":
  solveNQ()
