<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZGVzdHJveWluZy1hc3Rlcm9pZHMiLCJwcm9ibGVtIjp7InRpdGxlIjoiRGVzdHJveWluZyBBc3Rlcm9pZHMiLCJmcm9udGVuZElkIjoiMjEyNiIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIwODQ0OTkwIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjBUMDI6MjM6NDUuMTg2WiIsInN0YXRzIjp7InJ1bnRpbWUiOiI3NSBtcyIsIm1lbW9yeSI6IjM0IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjUzLjg1LCJtZW1vcnlQZXJjZW50aWxlIjo0NS4zNSwidG90YWxUZXN0cyI6NzUsInRlc3RzUGFzc2VkIjo3NX19XX0= -->

# 2126. Destroying Asteroids

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/destroying-asteroids/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/destroying-asteroids/submissions/2220844990/) | 75 ms (beats 53.85%) | 34 MB (beats 45.35%) | 75/75 | 2026-12-20 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def asteroidsDestroyed(self, mass: int, asteroids: list[int]) -> bool:
        asteroids.sort()
        for asteroid in asteroids:
            if mass >= asteroid:
                mass += asteroid
            else:
                return False
        return True
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
