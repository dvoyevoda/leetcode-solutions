class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        @cache
        def dp(row, col):
            if row + col == 0:
                return grid[0][0]

            ans = float("inf")

            if row > 0:
                ans = min(ans, dp(row - 1, col))
            if col > 0:
                ans = min(ans, dp(row, col - 1))


            return grid[row][col] + ans

        return dp(m - 1, n - 1)