class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        graph_map = defaultdict(list)
        n = len(isConnected)
        for i in range(n):
            for j in range(i+1, n):
                if isConnected[i][j] == 1:
                    graph_map[i].append(j)
                    graph_map[j].append(i)

        seen = set()
        ans = 0
        
        def dfs(node):
            seen.add(node)
            for neighbor in graph_map[node]:
                if neighbor not in seen:
                    dfs(neighbor)
        
        for i in range(n):
            if i not in seen:
                dfs(i)
                ans+=1

        return ans