<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoic3RyaW5nLXRvLWludGVnZXItYXRvaSIsInByb2JsZW0iOnsidGl0bGUiOiJTdHJpbmcgdG8gSW50ZWdlciAoYXRvaSkiLCJmcm9udGVuZElkIjoiOCIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI0MjQ5Mzg0IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjRUMjE6NTA6MjEuMzQ4WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIwIG1zIiwibWVtb3J5IjoiMTkuMyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxMDAsIm1lbW9yeVBlcmNlbnRpbGUiOjQzLjE2LCJ0b3RhbFRlc3RzIjoxMDk2LCJ0ZXN0c1Bhc3NlZCI6MTA5Nn19XX0= -->

# 8. String to Integer (atoi)

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/string-to-integer-atoi/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/string-to-integer-atoi/submissions/2224249384/) | 0 ms (beats 100%) | 19.3 MB (beats 43.16%) | 1096/1096 | 2026-12-24 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def myAtoi(self, s: str) -> int:
        signed = False
        negative = False
        start_count = False
        end_count = False
        number = []
        ans = 0

        str_number = {
            '0' : 0,
            '1' : 1,
            '2' : 2,
            '3' : 3,
            '4' : 4,
            '5' : 5,
            '6' : 6,
            '7' : 7,
            '8' : 8,
            '9' : 9
        }

        for char in s:
            if char.isdigit():
                if end_count:
                    break
                start_count = True

                number.append(char)
            else:
                if not start_count:
                    if char == '-':
                        if signed:
                            break
                        negative = True
                        signed = True
                    elif char == '+':
                        if signed:
                            break
                        signed = True
                    elif char == ' ':
                        if signed:
                            break
                        continue
                    else:
                        break
                else:
                    end_count = True
                    break
        if number:
            for digit in number:
                ans = ans * 10 + str_number[digit]
            if negative:
                ans *= -1
                if ans < -2**31:
                    ans = -2**31
            else:
                if ans > 2**31 - 1:
                    ans = 2**31 - 1

        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
