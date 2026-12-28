<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoic2VhcmNoLXN1Z2dlc3Rpb25zLXN5c3RlbSIsInByb2JsZW0iOnsidGl0bGUiOiJTZWFyY2ggU3VnZ2VzdGlvbnMgU3lzdGVtIiwiZnJvbnRlbmRJZCI6IjEyNjgiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyNjI0Nzc4NyIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTI4VDAwOjQ5OjU3LjQxNFoiLCJzdGF0cyI6eyJydW50aW1lIjoiNjggbXMiLCJtZW1vcnkiOiIyNS43IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjQ1LjAxLCJtZW1vcnlQZXJjZW50aWxlIjoyNi43OSwidG90YWxUZXN0cyI6NDMsInRlc3RzUGFzc2VkIjo0M319XX0= -->

# 1268. Search Suggestions System

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/search-suggestions-system/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/search-suggestions-system/submissions/2226247787/) | 68 ms (beats 45.01%) | 25.7 MB (beats 26.79%) | 43/43 | 2026-12-28 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.suggestions = []

class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        
        root = TrieNode()

        for product in products:
            node = root
            for c in product:
                if c not in node.children:
                    node.children[c] = TrieNode()
                node = node.children[c]

                node.suggestions.append(product)
                node.suggestions.sort()
                if len(node.suggestions) > 3:
                    node.suggestions.pop()
        
        ans = []

        node = root
        for c in searchWord:
            if c in node.children:
                node = node.children[c]
                ans.append(node.suggestions)
            else:
                node.children = {}
                ans.append([])
        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
