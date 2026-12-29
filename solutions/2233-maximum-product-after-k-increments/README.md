<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWF4aW11bS1wcm9kdWN0LWFmdGVyLWstaW5jcmVtZW50cyIsInByb2JsZW0iOnsidGl0bGUiOiJNYXhpbXVtIFByb2R1Y3QgQWZ0ZXIgSyBJbmNyZW1lbnRzIiwiZnJvbnRlbmRJZCI6IjIyMzMiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyNzAzNjk5MCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTI5VDAyOjM5OjE5Ljk0MVoiLCJzdGF0cyI6eyJydW50aW1lIjoiNDAxIG1zIiwibWVtb3J5IjoiMjguNSBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo2Ny43OCwibWVtb3J5UGVyY2VudGlsZSI6MzMuODksInRvdGFsVGVzdHMiOjc0LCJ0ZXN0c1Bhc3NlZCI6NzR9fV19 -->

# 2233. Maximum Product After K Increments

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/maximum-product-after-k-increments/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/maximum-product-after-k-increments/submissions/2227036990/) | 401 ms (beats 67.78%) | 28.5 MB (beats 33.89%) | 74/74 | 2026-12-29 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def maximumProduct(self, nums: list[int], k: int) -> int:
        heapify(nums)
        ans = 1

        for _ in range(k):
            num = heappop(nums)
            num += 1
            heappush(nums, num)

        for num in nums:
            ans = ans * num % (10**9 + 7)
        return ans 
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
