class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:

        def valid(row, col):
            return 0 <= row < m and 0 <= col < n and grid[row][col] == 1
        
        def dfs(row, col):
            for dx, dy in directions:
                next_row, next_col = row + dy, col + dx
                if valid(next_row, next_col) and (next_row, next_col) not in seen:
                    seen.add((next_row, next_col))
                    dfs(next_row, next_col)

        maximum = 0
        seen_offset = 0
        seen = set()
        m = len(grid)
        n = len(grid[0])
        directions = [(0,1),(1,0),(0,-1),(-1,0)]

        for row in range(m):
            for col in range(n):
                if grid[row][col] == 1 and (row, col) not in seen:
                    seen_offset = len(seen)
                    seen.add((row, col))
                    dfs(row, col)
                    maximum = max(maximum, len(seen) - seen_offset)
        
        return maximum