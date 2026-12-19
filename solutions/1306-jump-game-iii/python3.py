class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        def neighbors(node):
            jumps = (node + arr[node], node - arr[node])

            for jump in jumps:
                if jump >= 0 and jump < len(arr) and jump not in seen:
                    seen.add(jump)
                    neighbors(jump)

        seen = {start}
        neighbors(start)
        for index in seen:
            if arr[index] == 0:
                return True
        return False