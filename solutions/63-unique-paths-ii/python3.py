class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        @cache

        def dp(row, col):
                        
            if obstacleGrid[row][col] == 1:
                return 0
                
            if row + col == 0:
                return 1


            ways = 0

            if row > 0:
                ways += dp(row - 1, col)
            if col > 0:
                ways += dp(row, col - 1)

            return ways
        
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        return dp(m - 1, n - 1)