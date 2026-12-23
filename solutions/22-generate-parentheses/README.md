<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZ2VuZXJhdGUtcGFyZW50aGVzZXMiLCJwcm9ibGVtIjp7InRpdGxlIjoiR2VuZXJhdGUgUGFyZW50aGVzZXMiLCJmcm9udGVuZElkIjoiMjIiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMjkzMTQ2OSIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTIzVDAwOjI0OjQ5LjgxN1oiLCJzdGF0cyI6eyJydW50aW1lIjoiMCBtcyIsIm1lbW9yeSI6IjE5LjQgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTAwLCJtZW1vcnlQZXJjZW50aWxlIjoxMC44MiwidG90YWxUZXN0cyI6OCwidGVzdHNQYXNzZWQiOjh9fV19 -->

# 22. Generate Parentheses

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/generate-parentheses/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/generate-parentheses/submissions/2222931469/) | 0 ms (beats 100%) | 19.4 MB (beats 10.82%) | 8/8 | 2026-12-23 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        def backtrack(curr, opened, closed):
            if len(curr) == n * 2:
                ans.append("".join(curr))
                return

            if opened < n:
                curr.append("(")
                backtrack(curr, opened + 1, closed)
                curr.pop()
            if closed < opened:
                curr.append(")")
                backtrack(curr, opened, closed + 1)
                curr.pop()

        
        ans = []
        backtrack([], 0, 0)
        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
