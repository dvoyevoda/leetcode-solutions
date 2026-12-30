<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiY29tcGFyZS12ZXJzaW9uLW51bWJlcnMiLCJwcm9ibGVtIjp7InRpdGxlIjoiQ29tcGFyZSBWZXJzaW9uIE51bWJlcnMiLCJmcm9udGVuZElkIjoiMTY1IiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjc4MTI0NzciLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0zMFQwMzozMDo0OC4yNzJaIiwic3RhdHMiOnsicnVudGltZSI6IjAgbXMiLCJtZW1vcnkiOiIxOS40IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjEwMCwibWVtb3J5UGVyY2VudGlsZSI6OC44OCwidG90YWxUZXN0cyI6OTEsInRlc3RzUGFzc2VkIjo5MX19XX0= -->

# 165. Compare Version Numbers

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/compare-version-numbers/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/compare-version-numbers/submissions/2227812477/) | 0 ms (beats 100%) | 19.4 MB (beats 8.88%) | 91/91 | 2026-12-30 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        v1_split = version1.split(".")
        v2_split = version2.split(".")

        bigger = v1_split if len(v1_split) > len(v2_split) else v2_split
        smaller = v1_split if len(v1_split) < len(v2_split) else v2_split

        if len(v1_split) > len(v2_split):
            for i in range(len(v1_split)):
                if not str(v1_split[i]).isdigit():
                    continue
                v1_val = int(v1_split[i])
                v2_val = 0 if i > len(v2_split)-1 else int(v2_split[i])


                if v1_val < v2_val:
                    return -1
                if v1_val > v2_val:
                    return 1

        else:
            for i in range(len(v2_split)):
                if not str(v2_split[i]).isdigit():
                    continue
                v2_val = int(v2_split[i])
                v1_val = 0 if i > len(v1_split)-1 else int(v1_split[i])


                if v1_val < v2_val:
                    return -1
                if v1_val > v2_val:
                    return 1


        return 0


```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
