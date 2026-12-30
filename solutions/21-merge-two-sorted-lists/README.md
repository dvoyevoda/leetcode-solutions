<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWVyZ2UtdHdvLXNvcnRlZC1saXN0cyIsInByb2JsZW0iOnsidGl0bGUiOiJNZXJnZSBUd28gU29ydGVkIExpc3RzIiwiZnJvbnRlbmRJZCI6IjIxIiwiZGlmZmljdWx0eSI6IkVhc3kiLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI4MzMwMjcwIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMzBUMTY6NTg6MDkuNDg5WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxIG1zIiwibWVtb3J5IjoiMTkuMyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoyOS4wMSwibWVtb3J5UGVyY2VudGlsZSI6MzEuOCwidG90YWxUZXN0cyI6MjA4LCJ0ZXN0c1Bhc3NlZCI6MjA4fX1dfQ== -->

# 21. Merge Two Sorted Lists

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/merge-two-sorted-lists/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/merge-two-sorted-lists/submissions/2228330270/) | 1 ms (beats 29.01%) | 19.3 MB (beats 31.8%) | 208/208 | 2026-12-30 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        
        # find start point
        if not list1 or not list2:
            return list1 or list2

        if list1.val < list2.val:
            newList, list1 = list1, list1.next
        else:
            newList, list2 = list2, list2.next

        ans = newList

        while list1 and list2:

            if list1.val < list2.val:
                newList.next = list1
                list1 = list1.next
            else:
                newList.next = list2
                list2 = list2.next
            newList = newList.next

        if newList:
            newList.next = list1 if list1 else list2

        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
