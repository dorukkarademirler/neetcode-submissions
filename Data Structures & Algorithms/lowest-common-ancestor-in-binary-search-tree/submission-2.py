# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def findthecommon(node, p1, q1):
            if not node:
                return None
            if p1.val == node.val or q1.val == node.val:
                return node
            elif p1.val > node.val and q1.val > node.val:
                return findthecommon(node.right, p, q)
            elif q1.val < node.val and p1.val < node.val:
                return findthecommon(node.left, p, q )
            else:
                return node
         
        return findthecommon(root, p ,q)