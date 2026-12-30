class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        new_matrix = [[' '] * n for _ in range(n)]
        
       # 0 0 - > 0 3
       # 0 1 - > 1 3
       # 0 2 - > 2 3

      #  1 0 - > 0 2
      #  1 1 - > 1 2
       # 1 2 - > 2 2
      #  1 3 - > 3 2

        n = len(matrix)

        for i in range(n):
            for j in range(n):
                new_matrix[j][n - i - 1] = matrix[i][j]
        
        matrix[:] = new_matrix
        print(new_matrix)

