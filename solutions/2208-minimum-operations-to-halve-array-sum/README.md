<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWluaW11bS1vcGVyYXRpb25zLXRvLWhhbHZlLWFycmF5LXN1bSIsInByb2JsZW0iOnsidGl0bGUiOiJNaW5pbXVtIE9wZXJhdGlvbnMgdG8gSGFsdmUgQXJyYXkgU3VtIiwiZnJvbnRlbmRJZCI6IjIyMDgiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDcyNzk1NyIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTE5VDE4OjEzOjAzLjcxOVoiLCJzdGF0cyI6eyJydW50aW1lIjoiMjYyIG1zIiwibWVtb3J5IjoiMzIuNiBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo2My4zOCwibWVtb3J5UGVyY2VudGlsZSI6NTYuMSwidG90YWxUZXN0cyI6NjIsInRlc3RzUGFzc2VkIjo2Mn19XX0= -->

# 2208. Minimum Operations to Halve Array Sum

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/minimum-operations-to-halve-array-sum/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/minimum-operations-to-halve-array-sum/submissions/2220727957/) | 262 ms (beats 63.38%) | 32.6 MB (beats 56.1%) | 62/62 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def halveArray(self, nums: list[int]) -> int:
        currSum = sum(nums)
        halfSum = currSum / 2
        operations = 0

        nums = [-n for n in nums]
        heapq.heapify(nums)


        while currSum > halfSum:
            largest = heapq.heappop(nums)
            largest /= 2
            currSum -= abs(largest)
            operations += 1
            heapq.heappush(nums, largest)
        
        return operations

```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
