<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZGVsZXRlLW5vZGUtaW4tYS1saW5rZWQtbGlzdCIsInByb2JsZW0iOnsidGl0bGUiOiJEZWxldGUgTm9kZSBpbiBhIExpbmtlZCBMaXN0IiwiZnJvbnRlbmRJZCI6IjIzNyIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI4NDAzNDkyIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMzBUMTg6MzU6MjUuNTEzWiIsInN0YXRzIjp7InJ1bnRpbWUiOiI1MCBtcyIsIm1lbW9yeSI6IjE5LjYgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NDYuNTIsIm1lbW9yeVBlcmNlbnRpbGUiOjE3LjU3LCJ0b3RhbFRlc3RzIjo0MSwidGVzdHNQYXNzZWQiOjQxfX1dfQ== -->

# 237. Delete Node in a Linked List

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/delete-node-in-a-linked-list/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/delete-node-in-a-linked-list/submissions/2228403492/) | 50 ms (beats 46.52%) | 19.6 MB (beats 17.57%) | 41/41 | 2026-12-30 |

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
    def deleteNode(self, node):
        """
        :type node: ListNode
        :rtype: void Do not return anything, modify node in-place instead.
        """
        
        node.val = node.next.val
        node.next = node.next.next
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
