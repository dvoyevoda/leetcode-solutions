class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        inDegreeMap = defaultdict(int)
        ans = []

        for edge in edges:
            inDegreeMap[edge[1]] += 1
            inDegreeMap[edge[0]] += 0
        
        for node in inDegreeMap:
            if inDegreeMap[node] == 0:
                ans.append(node)
        return ans