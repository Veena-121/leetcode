
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:

        r = len(matrix)
        c = len(matrix[0])

        def infi(matrix, row, col):

            for i in range(r):
                if matrix[i][col] != 0:
                    matrix[i][col] = float('inf')

            for j in range(c):
                if matrix[row][j] != 0:
                    matrix[row][j] = float('inf')

        
        for i in range(r):
            for j in range(c):
                if matrix[i][j] == 0:
                    infi(matrix, i, j)

       
        for i in range(r):
            for j in range(c):
                if matrix[i][j] == float('inf'):
                    matrix[i][j] = 0
