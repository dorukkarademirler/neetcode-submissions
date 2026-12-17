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
            # ilk elemandayim curr = 1
            next_element = curr.next # 2
            curr.next = prev # 1 -> None
            prev = curr # 1
            curr = next_element # siradaki

        return prev
