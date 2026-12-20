<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiYm9hdHMtdG8tc2F2ZS1wZW9wbGUiLCJwcm9ibGVtIjp7InRpdGxlIjoiQm9hdHMgdG8gU2F2ZSBQZW9wbGUiLCJmcm9udGVuZElkIjoiODgxIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjA5MDI5NjQiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yMFQwMzoxOTo0OS4wNzlaIiwic3RhdHMiOnsicnVudGltZSI6IjUzIG1zIiwibWVtb3J5IjoiMjUgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MzQuNDQsIm1lbW9yeVBlcmNlbnRpbGUiOjk1LjQ2LCJ0b3RhbFRlc3RzIjo4MCwidGVzdHNQYXNzZWQiOjgwfX1dfQ== -->

# 881. Boats to Save People

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/boats-to-save-people/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/boats-to-save-people/submissions/2220902964/) | 53 ms (beats 34.44%) | 25 MB (beats 95.46%) | 80/80 | 2026-12-20 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort(reverse=True)

        left = 0
        right = len(people) - 1
        boats = 0

        while left <= right:
            if people[left] + people[right] <= limit:
                left += 1
                right -= 1
            else:
                left += 1
            boats += 1
        return boats
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
