# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None

        #  1 -> 2 -> 3 -> None
        #  3 -> 2 -> 1 -> None
        prev = None
        curr = head
        while curr:
            next_element = curr.next
            curr.next = prev
            prev = curr
            curr = next_element

        return prev
