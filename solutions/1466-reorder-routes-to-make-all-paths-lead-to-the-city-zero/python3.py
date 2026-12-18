class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        graph = defaultdict(list)
        roads = set()
        for x, y in connections:
            graph[x].append(y)
            graph[y].append(x)
            roads.add((x,y))
        
        def dfs(node):
            ans = 0
            for neighbor in graph[node]:
                if neighbor not in seen:
                    if (node, neighbor) in roads:
                        ans += 1
                    seen.add(neighbor)
                    ans += dfs(neighbor)
            return ans
        seen = {0}
        return dfs(0)