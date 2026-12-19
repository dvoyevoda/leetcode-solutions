class Solution:
    def maximumDetonation(self, bombs: list[list[int]]) -> int:
        def neighbors(bomb):
            count = 1
            for neigbor in graph[bomb]:
                if neigbor not in seen:
                    seen.add(neigbor)
                    count += neighbors(neigbor)
            return count

        graph = defaultdict(list)

        for i in range(len(bombs)):
            x1, y1, r1 = bombs[i]
            for j in range(len(bombs)):
                x2, y2, _ = bombs[j]

                if (x1 - x2)**2 + (y1 - y2)**2 <= r1**2 and i != j: 
                    graph[i].append(j)
        
        maximum = 0

        for i in range(len(bombs)):
            seen = set()
            if i not in seen:
                seen.add(i)
                maximum = max(maximum, neighbors(i))

        return maximum
