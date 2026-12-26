# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        height = 0
        def rightside(node, depth):
            nonlocal result
            nonlocal height
            if not node:
                return
            if depth > height:
                result.append(node.val)
                height = depth
            rightside(node.right, depth + 1)
            rightside(node.left, depth + 1)
        rightside(root, 1)
        return result
