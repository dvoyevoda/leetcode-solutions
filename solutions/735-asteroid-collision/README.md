<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiYXN0ZXJvaWQtY29sbGlzaW9uIiwicHJvYmxlbSI6eyJ0aXRsZSI6IkFzdGVyb2lkIENvbGxpc2lvbiIsImZyb250ZW5kSWQiOiI3MzUiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIxNTAwMjU2NiIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTExVDIwOjAxOjA3LjUyMFoiLCJzdGF0cyI6eyJydW50aW1lIjoiOCBtcyIsIm1lbW9yeSI6IjIwLjMgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MjUuMjYsIm1lbW9yeVBlcmNlbnRpbGUiOjEwLjQ5LCJ0b3RhbFRlc3RzIjoyNzYsInRlc3RzUGFzc2VkIjoyNzZ9fV19 -->

# 735. Asteroid Collision

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/asteroid-collision/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/asteroid-collision/submissions/2215002566/) | 8 ms (beats 25.26%) | 20.3 MB (beats 10.49%) | 276/276 | 2026-12-11 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        if asteroids:
            stack = [asteroids[0]]
        else:
            return []

        for i in range (1, len(asteroids)):
            asteroid = asteroids[i]
            curr_destroyed = False
            while stack:
                # check for collision
                if asteroid < 0 and stack[-1] > 0:
                    # if current is smaller destory current
                    if abs(asteroid) < abs(stack[-1]):
                        curr_destroyed = True
                        break
                    # if old is smaller destroy old
                    elif abs(asteroid) > abs(stack[-1]):
                        stack.pop()
                    # if both same size destroy both
                    else:
                        stack.pop()
                        curr_destroyed = True
                        break
                else:
                    break
            if not curr_destroyed:
                stack.append(asteroid)
        
        return stack
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
