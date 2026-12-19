class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        def get_coords(square):
            r_from_bottom = (square - 1) // n
            c_offset = (square - 1) % n
            r = n - 1 - r_from_bottom
            c = c_offset if r_from_bottom % 2 == 0 else n - 1 - c_offset
            return r, c

        visited = {1}
        n = len(board)
        queue = deque([(1, 0)]) # curr square, moves
        target = n*n

        while queue:
            curr, moves = queue.popleft()

            for die in range(1,7):
                nxt = curr + die
                if nxt > target:
                    break

                r, c = get_coords(nxt)

                dest = board[r][c] if board[r][c] != -1 else nxt

                if dest == target:
                    return moves + 1
                if dest not in visited:
                    visited.add(dest)
                    queue.append((dest, moves + 1))

        return -1