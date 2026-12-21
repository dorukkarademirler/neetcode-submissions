# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        while head:
            nextval = head.next # 1 i tutuyor
            head.next = prev # 0 none a bakiyor
            prev = head # prev 0 oldu
            head = nextval # 
            
        return prev

