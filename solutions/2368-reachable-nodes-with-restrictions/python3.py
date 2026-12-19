class Solution:
    def reachableNodes(self, n: int, edges: list[list[int]], restricted: list[int]) -> int:
        graph = defaultdict(list)
        nodes_visited = {0}
        restricted = set(restricted)
        for x, y in edges:
            graph[x].append(y)
            graph[y].append(x)

        def dfs(node):
            for neighbor in graph[node]:
                if neighbor not in restricted and neighbor not in nodes_visited:
                    nodes_visited.add(neighbor)
                    dfs(neighbor)
        
        dfs(0)

        return len(nodes_visited)