<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiaW1wbGVtZW50LXRyaWUtcHJlZml4LXRyZWUiLCJwcm9ibGVtIjp7InRpdGxlIjoiSW1wbGVtZW50IFRyaWUgKFByZWZpeCBUcmVlKSIsImZyb250ZW5kSWQiOiIyMDgiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyNjI1NjgzOCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTI4VDAxOjMzOjM1Ljc5NFoiLCJzdGF0cyI6eyJydW50aW1lIjoiNTIgbXMiLCJtZW1vcnkiOiIzNC42IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjY4LjUyLCJtZW1vcnlQZXJjZW50aWxlIjoyMS43NCwidG90YWxUZXN0cyI6MTcsInRlc3RzUGFzc2VkIjoxN319XX0= -->

# 208. Implement Trie (Prefix Tree)

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/implement-trie-prefix-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/implement-trie-prefix-tree/submissions/2226256838/) | 52 ms (beats 68.52%) | 34.6 MB (beats 21.74%) | 17/17 | 2026-12-28 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False

class Trie:

    def __init__(self):
        self.root = TrieNode()


    def insert(self, word: str) -> None:
        node = self.root   
        for c in (word):           
            if c not in node.children:
               node.children[c] = TrieNode()
            node = node.children[c]   
        node.isEnd = True  

    def search(self, word: str) -> bool:
        node = self.root
        for c in word:
            if c in node.children:
                node = node.children[c]
            else:
                return False
        if node.isEnd:
            return True
        return False

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for c in prefix:
            if c in node.children:
                node = node.children[c]
            else:
                return False
        return True


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
