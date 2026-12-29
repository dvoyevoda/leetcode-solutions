<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiaW50ZWdlci10by1yb21hbiIsInByb2JsZW0iOnsidGl0bGUiOiJJbnRlZ2VyIHRvIFJvbWFuIiwiZnJvbnRlbmRJZCI6IjEyIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjc3MDAxMTQiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yOVQyMDowMDo1NC4yMTJaIiwic3RhdHMiOnsicnVudGltZSI6IjEwIG1zIiwibWVtb3J5IjoiMTkuMyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoyMy42NCwibWVtb3J5UGVyY2VudGlsZSI6MjkuMDYsInRvdGFsVGVzdHMiOjM5OTksInRlc3RzUGFzc2VkIjozOTk5fX1dfQ== -->

# 12. Integer to Roman

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/integer-to-roman/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/integer-to-roman/submissions/2227700114/) | 10 ms (beats 23.64%) | 19.3 MB (beats 29.06%) | 3999/3999 | 2026-12-29 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def intToRoman(self, num: int) -> str:
        romanDict = {
            1 : 'I',
            4:  'IV',
            5 : 'V',
            9 : 'IX',
            10 : 'X',
            40 : 'XL',
            50 : 'L',
            90 : 'XC',
            100 : 'C',
            400 : 'CD',
            500 : 'D',
            900 : 'CM',
            1000 : 'M'
        }

        values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        ans = ""
        index = 0

        while num:
            value = values[index]
            if num >= value:
                num -= value
                ans += (romanDict[value])
            else:
                index += 1

        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
