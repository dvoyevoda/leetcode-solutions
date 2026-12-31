<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiaW50ZXJzZWN0aW9uLW9mLXR3by1saW5rZWQtbGlzdHMiLCJwcm9ibGVtIjp7InRpdGxlIjoiSW50ZXJzZWN0aW9uIG9mIFR3byBMaW5rZWQgTGlzdHMiLCJmcm9udGVuZElkIjoiMTYwIiwiZGlmZmljdWx0eSI6IkVhc3kiLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI4NTA3MDIwIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMzFUMDA6NDQ6NTkuMzAwWiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxMzEgbXMiLCJtZW1vcnkiOiI0MS4xIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjUuMzEsIm1lbW9yeVBlcmNlbnRpbGUiOjYuMzcsInRvdGFsVGVzdHMiOjQxLCJ0ZXN0c1Bhc3NlZCI6NDF9fV19 -->

# 160. Intersection of Two Linked Lists

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/intersection-of-two-linked-lists/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/intersection-of-two-linked-lists/submissions/2228507020/) | 131 ms (beats 5.31%) | 41.1 MB (beats 6.37%) | 41/41 | 2026-12-31 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        seen = set()

        while headA:
            if headA in seen:
                return headA
            seen.add(headA)
            headA = headA.next

        while headB:
            if headB in seen:
                return headB
            seen.add(headB)
            headB = headB.next

        return None
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
