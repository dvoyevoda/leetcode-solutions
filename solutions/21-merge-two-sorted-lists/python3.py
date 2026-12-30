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