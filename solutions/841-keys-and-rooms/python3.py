class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        seen = {0}

        def dfs(room):
            for key in room:
                if key not in seen:
                    seen.add(key)
                    dfs(rooms[key])
        dfs(rooms[0])
        return len(seen) == len(rooms)