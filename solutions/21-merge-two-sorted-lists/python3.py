# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        
        # find start point
        if list1 and list2:
            if list1.val < list2.val:
                newList = list1  
                list1 = list1.next
            else:
                newList = list2
                list2 = list2.next
        elif list1:
            newList = list1
            list1 = list1.next
        elif list2:
            newList = list2
            list2 = list2.next
        else:
            newList = list1

        ans = newList

        while list1 or list2:
            
            if list1 and list2:
                if list1.val < list2.val:
                    newList.next = list1
                    list1 = list1.next
                    newList = newList.next
                elif list2.val < list1.val:
                    newList.next = list2
                    list2 = list2.next
                    newList = newList.next
                else:
                    newList.next = list1
                    list1 = list1.next
                    newList = newList.next

                    newList.next = list2
                    list2 = list2.next
                    newList = newList.next



            elif list1:
                newList.next = list1
                newList = newList.next
                list1 = list1.next
                
            elif list2:
                newList.next = list2
                newList = newList.next
                list2 = list2.next

        return ans