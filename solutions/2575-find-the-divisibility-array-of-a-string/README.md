<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZmluZC10aGUtZGl2aXNpYmlsaXR5LWFycmF5LW9mLWEtc3RyaW5nIiwicHJvYmxlbSI6eyJ0aXRsZSI6IkZpbmQgdGhlIERpdmlzaWJpbGl0eSBBcnJheSBvZiBhIFN0cmluZyIsImZyb250ZW5kSWQiOiIyNTc1IiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjcwMzk1OTEiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yOVQwMjo0ODoyNS4zNzZaIiwic3RhdHMiOnsicnVudGltZSI6Ijc0IG1zIiwibWVtb3J5IjoiMjIuMSBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo2OS43MywibWVtb3J5UGVyY2VudGlsZSI6MTYuMjIsInRvdGFsVGVzdHMiOjUxLCJ0ZXN0c1Bhc3NlZCI6NTF9fV19 -->

# 2575. Find the Divisibility Array of a String

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/find-the-divisibility-array-of-a-string/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/find-the-divisibility-array-of-a-string/submissions/2227039591/) | 74 ms (beats 69.73%) | 22.1 MB (beats 16.22%) | 51/51 | 2026-12-29 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def divisibilityArray(self, word: str, m: int) -> List[int]:
        ans = []
        prefix = 0

        for num in word:
            prefix = (prefix * 10 + int(num)) % m
            if prefix == 0:
                ans.append(1)
            else:
                ans.append(0)

        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
