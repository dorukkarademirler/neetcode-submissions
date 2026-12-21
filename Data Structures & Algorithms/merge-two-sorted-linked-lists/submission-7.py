# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode()
        head.next = list2
        if not list1:
            return list2
        if not list2:
            return list1
        list2 = head
        # 1 20 40
        # 1 2 3
        while list1:
            if list2.next is not None:
                if list1.val < list2.next.val: # 1 - 1 e esit girdik
                    currlist1 = list1
                    uc = list2.next  # 3 u tutuyoruz mavide
                    iki = list1.next
                    list2.next, currlist1.next = currlist1, uc
                    list1 = iki
                    continue
                list2 = list2.next
            else:
                list2.next = list1
                break
            
        return head.next