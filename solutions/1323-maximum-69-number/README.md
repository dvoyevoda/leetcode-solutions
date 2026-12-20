<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWF4aW11bS02OS1udW1iZXIiLCJwcm9ibGVtIjp7InRpdGxlIjoiTWF4aW11bSA2OSBOdW1iZXIiLCJmcm9udGVuZElkIjoiMTMyMyIsImRpZmZpY3VsdHkiOiJFYXN5IiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDkxMDI2MSIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTIwVDAzOjI2OjQxLjc1M1oiLCJzdGF0cyI6eyJydW50aW1lIjoiMCBtcyIsIm1lbW9yeSI6IjE5LjMgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTAwLCJtZW1vcnlQZXJjZW50aWxlIjoyMy40MywidG90YWxUZXN0cyI6MTUzLCJ0ZXN0c1Bhc3NlZCI6MTUzfX1dfQ== -->

# 1323. Maximum 69 Number

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/maximum-69-number/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/maximum-69-number/submissions/2220910261/) | 0 ms (beats 100%) | 19.3 MB (beats 23.43%) | 153/153 | 2026-12-20 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def maximum69Number (self, num: int) -> int:
        stringNum = str(num)
        maxNum = num

        for i in range(len(stringNum)):
            newNum = stringNum[:i] + "9" + stringNum[i + 1:]
            maxNum = max(maxNum, int(newNum))

        return maxNum
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
