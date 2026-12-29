<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibmV0d29yay1kZWxheS10aW1lIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ik5ldHdvcmsgRGVsYXkgVGltZSIsImZyb250ZW5kSWQiOiI3NDMiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyNzY1NTIwNSIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTI5VDE4OjI2OjI1LjgyMFoiLCJzdGF0cyI6eyJydW50aW1lIjoiMTQgbXMiLCJtZW1vcnkiOiIyMS4zIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjY1LjE1LCJtZW1vcnlQZXJjZW50aWxlIjo2My4zOSwidG90YWxUZXN0cyI6NTYsInRlc3RzUGFzc2VkIjo1Nn19XX0= -->

# 743. Network Delay Time

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/network-delay-time/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/network-delay-time/submissions/2227655205/) | 14 ms (beats 65.15%) | 21.3 MB (beats 63.39%) | 56/56 | 2026-12-29 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for x, y, z in times:
            graph[x - 1].append([y - 1, z])
        
        distances = [inf] * n
        distances[k - 1] = 0
        heap = [(0, k - 1)]
        while heap:
            curr_dist, node = heappop(heap)
            if curr_dist > distances[node]:
                continue
            
            for neighbor, weight in graph[node]:
                dist = curr_dist + weight
                if dist < distances[neighbor]:
                    distances[neighbor] = dist
                    heappush(heap, (dist, neighbor))
        ans = max(distances)
        return ans if ans < inf else -1
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
