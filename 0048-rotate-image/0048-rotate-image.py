class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        n=len(matrix)
        res=[[0 for _ in range(n)] for _ in range(n)]

        for i in range(0,n):
            for j in range(0,n):
                res[j][(n-1)-i]= matrix[i][j]

        for i in range(0,n):
            for j in range(0,n):
                matrix[i][j]= res[i][j]

            

        
        