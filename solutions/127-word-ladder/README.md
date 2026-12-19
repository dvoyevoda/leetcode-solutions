<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoid29yZC1sYWRkZXIiLCJwcm9ibGVtIjp7InRpdGxlIjoiV29yZCBMYWRkZXIiLCJmcm9udGVuZElkIjoiMTI3IiwiZGlmZmljdWx0eSI6IkhhcmQiLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIwNzAxNzY4IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMTlUMTc6MzI6NDguNzI0WiIsInN0YXRzIjp7InJ1bnRpbWUiOiI2OSBtcyIsIm1lbW9yeSI6IjI3LjYgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NzguMDUsIm1lbW9yeVBlcmNlbnRpbGUiOjcuODMsInRvdGFsVGVzdHMiOjU3LCJ0ZXN0c1Bhc3NlZCI6NTd9fV19 -->

# 127. Word Ladder

![Hard difficulty](https://img.shields.io/badge/Difficulty-Hard-BC303C?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/word-ladder/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/word-ladder/submissions/2220701768/) | 69 ms (beats 78.05%) | 27.6 MB (beats 7.83%) | 57/57 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        wordVariations = defaultdict(list)

        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + '*' + word[i+1:]
                wordVariations[pattern].append(word)

        queue = deque([(beginWord, 1)])
        seen = {beginWord}

        while queue:
            curr, steps = queue.popleft()

            if curr == endWord:
                return steps
            
            patterns = []
            for i in range(len(curr)):
                patterns.append(curr[:i] + '*' + curr[i+1:])
            
            for pattern in patterns:
                for word in wordVariations[pattern]:
                    if word not in seen:
                        seen.add(word)
                        queue.append((word, steps + 1))
        return 0
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
