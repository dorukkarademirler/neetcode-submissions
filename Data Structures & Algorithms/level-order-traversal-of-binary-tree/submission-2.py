# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        result = []
        counter = 1
        if root is None:
            return []
        def bfs(node):
            nonlocal counter
            if not node:
                return None
            order = []
            queue = deque([node])

            while queue:
                temp_list = []

                h = counter 
                missing = 0
                while h > 0:
                    elem = queue.popleft()
                    temp_list.append(elem.val) 
                    # 1, 2, 4 ,8, 16 
                    if elem.left:
                        queue.append(elem.left)
                    if elem.right:
                        queue.append(elem.right)
                    if not elem.left:
                        missing += 1
                    if not elem.right:
                        missing += 1
                    
                    h -= 1

          
                counter = len(temp_list) * 2 - missing
            
                
                order.append(temp_list)


            return order
        
        return bfs(root)
