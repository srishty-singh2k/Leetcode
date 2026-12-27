class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        
        #TC=O(n**2) SC=O(1)
        #Transpose
        for i in range(len(matrix)):
            for j in range(i):
                matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
        #Reverse
        for r in range(len(matrix)):
            matrix[r].reverse()
        
            