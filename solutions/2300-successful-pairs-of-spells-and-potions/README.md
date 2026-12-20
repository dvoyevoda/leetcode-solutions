<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoic3VjY2Vzc2Z1bC1wYWlycy1vZi1zcGVsbHMtYW5kLXBvdGlvbnMiLCJwcm9ibGVtIjp7InRpdGxlIjoiU3VjY2Vzc2Z1bCBQYWlycyBvZiBTcGVsbHMgYW5kIFBvdGlvbnMiLCJmcm9udGVuZElkIjoiMjMwMCIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIxNDY5NzE1IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjBUMjM6MTU6NTUuNTc5WiIsInN0YXRzIjp7InJ1bnRpbWUiOiI3MTAgbXMiLCJtZW1vcnkiOiI0NC44IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjU0LjgxLCJtZW1vcnlQZXJjZW50aWxlIjo4Mi43NywidG90YWxUZXN0cyI6NTcsInRlc3RzUGFzc2VkIjo1N319XX0= -->

# 2300. Successful Pairs of Spells and Potions

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/successful-pairs-of-spells-and-potions/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/successful-pairs-of-spells-and-potions/submissions/2221469715/) | 710 ms (beats 54.81%) | 44.8 MB (beats 82.77%) | 57/57 | 2026-12-20 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        # spell * potion >= success
        # potion >= success / spell
        
        potions.sort()
        ans = []

        for spell in spells:
            left = 0
            right = len(potions) - 1
            miniumum_potion_strength = success / spell

            while left <= right:
                middle = (left + right) // 2

                if potions[middle] >= miniumum_potion_strength:
                    right = middle - 1
                else:
                    left = middle + 1
            
            pair_count = len(potions) - left

            ans.append(pair_count)

        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
