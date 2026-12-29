class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(list)
        for x, y, z in flights:
            graph[x].append([y, z])

        stops = [inf] * n
        heap = [(0, src, 0)] # distance, node

        while heap:
            curr_dist, node, stop_count = heappop(heap)
            if node == dst:
                return curr_dist
            if stop_count >= stops[node] or stop_count > k:
                continue

            stops[node] = stop_count
            for neighbor, weight in graph[node]:
                heappush(heap, (curr_dist + weight, neighbor, stop_count + 1))
        
        return -1