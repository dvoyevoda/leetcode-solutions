<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiYWRkLXR3by1udW1iZXJzIiwicHJvYmxlbSI6eyJ0aXRsZSI6IkFkZCBUd28gTnVtYmVycyIsImZyb250ZW5kSWQiOiIyIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjgzMDcxNTIiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0zMFQxNjoyODo0My4xMTBaIiwic3RhdHMiOnsicnVudGltZSI6IjIgbXMiLCJtZW1vcnkiOiIxOS42IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjk0LjEzLCJtZW1vcnlQZXJjZW50aWxlIjoxMi4wMywidG90YWxUZXN0cyI6MTU2OSwidGVzdHNQYXNzZWQiOjE1Njl9fV19 -->

# 2. Add Two Numbers

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/add-two-numbers/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/add-two-numbers/submissions/2228307152/) | 2 ms (beats 94.13%) | 19.6 MB (beats 12.03%) | 1569/1569 | 2026-12-30 |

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
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        sum_list = ListNode()
        ans = sum_list
        carry = 0

        curr1, curr2 = l1, l2

        while curr1 or curr2:

            total = carry
            carry = 0
            if curr1:
                total += curr1.val
            if curr2:
                total += curr2.val

            if total >= 10:
                carry = total // 10
                total = total % 10
            
            sum_list.val = total

            if curr1:
                curr1 = curr1.next
            if curr2:
                curr2 = curr2.next
            
            if curr1 or curr2:
                sum_list.next = ListNode()
                sum_list = sum_list.next
            else:
                if carry:
                    sum_list.next = ListNode(carry)

        return ans
                
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
