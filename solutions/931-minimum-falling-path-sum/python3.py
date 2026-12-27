class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        m = len(matrix)
        n = len(matrix[0])
        @cache
        def dp(row, col):
            if row == 0:
                return matrix[0][col]


            return matrix[row][col] + min(
                dp(row - 1, col),
                dp(row - 1, max(0, col - 1)),
                dp(row - 1, min(col + 1, n - 1))
            )

        return min(dp(m - 1, col) for col in range(n))
        
