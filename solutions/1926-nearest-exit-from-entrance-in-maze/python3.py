class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        def valid(row, col):
            return 0 <= row < m and 0 <= col < n and maze[row][col] == '.'

        m = len(maze)
        n = len(maze[0])
        seen = {(entrance[0], entrance[1])}
        queue = deque([(entrance[0], entrance[1], 0)])
        directions = [(0,1),(1,0),(-1,0),(0,-1)]

        while queue:
            row, col, steps = queue.popleft()
            if (col == 0 or col == n - 1 or row == 0 or row == m - 1) and ((row, col) != (entrance[0], entrance[1])):
                return steps
            
            for dx, dy in directions:
                next_row, next_col = row + dy, col + dx
                if valid(next_row, next_col) and (next_row, next_col) not in seen:
                    seen.add((next_row, next_col))
                    queue.append((next_row, next_col, steps + 1))
        return -1