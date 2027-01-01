<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWluaW11bS13aW5kb3ctc3Vic3RyaW5nIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ik1pbmltdW0gV2luZG93IFN1YnN0cmluZyIsImZyb250ZW5kSWQiOiI3NiIsImRpZmZpY3VsdHkiOiJIYXJkIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyOTE0NDY4MSIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI3LTAxLTAxVDAwOjIzOjAxLjk0NloiLCJzdGF0cyI6eyJydW50aW1lIjoiMTU2IG1zIiwibWVtb3J5IjoiMjAgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MjIuNjgsIm1lbW9yeVBlcmNlbnRpbGUiOjE2LjI0LCJ0b3RhbFRlc3RzIjoyNjgsInRlc3RzUGFzc2VkIjoyNjh9fV19 -->

# 76. Minimum Window Substring

![Hard difficulty](https://img.shields.io/badge/Difficulty-Hard-BC303C?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/minimum-window-substring/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/minimum-window-substring/submissions/2229144681/) | 156 ms (beats 22.68%) | 20 MB (beats 16.24%) | 268/268 | 2027-01-01 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_counts = Counter(t)
        s_counts = defaultdict(int)
        requirement_count = 0
        ans = ""

        left = right = 0

        while right < len(s):
            s_counts[s[right]] += 1

            if s_counts[s[right]] == t_counts[s[right]]:
                requirement_count += 1

            while requirement_count == len(t_counts):
                current = s[left:right + 1]
                if not ans or len(current) < len(ans):
                    ans = current
      
                s_counts[s[left]] -= 1
                if s_counts[s[left]] < t_counts[s[left]]:
                    requirement_count -= 1
                left += 1
            
            right += 1

        return ans

```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
