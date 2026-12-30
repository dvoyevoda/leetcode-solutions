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
                